"""Publish MachineEvent JSON to an MQTT broker without controlling machines."""
from __future__ import annotations

from collections.abc import Callable
from contextlib import suppress
from threading import Event
from urllib.parse import unquote, urlsplit

from factorylens.events import MachineEvent


class MqttPublishError(RuntimeError):
    """The broker did not confirm the event."""


class MqttEventPublisher:
    """Publish one event with QoS 1; retries and deduplication belong to the caller."""

    def __init__(
        self,
        broker_url: str,
        topic: str,
        *,
        timeout: float = 10.0,
        client_factory: Callable[[], object] | None = None,
    ) -> None:
        try:
            url = urlsplit(broker_url)
            host, port = url.hostname, url.port
            if (
                url.scheme not in {"mqtt", "mqtts"}
                or not host
                or url.path not in {"", "/"}
                or url.query
                or url.fragment
                or (url.password is not None and not url.username)
                or (url.username is not None and url.scheme != "mqtts")
                or port == 0
            ):
                raise ValueError
        except ValueError:
            raise ValueError("Invalid MQTT broker URL") from None
        if not topic or any(c in topic for c in ("+", "#", "\x00")) or len(topic.encode()) > 65535:
            raise ValueError("Invalid MQTT publish topic")
        if timeout <= 0:
            raise ValueError("Timeout must be positive")
        self._host = host
        self._port = port or (8883 if url.scheme == "mqtts" else 1883)
        self._tls = url.scheme == "mqtts"
        self._username = unquote(url.username) if url.username is not None else None
        self._password = unquote(url.password) if url.password is not None else None
        self._topic = topic
        self._timeout = timeout
        self._factory = client_factory

    def publish(self, event: MachineEvent) -> None:
        """Publish the unmodified event schema and wait for broker acknowledgement."""
        if self._factory is None:
            try:
                from paho.mqtt.client import CallbackAPIVersion, Client
            except ImportError:
                raise MqttPublishError("Install factorylens[mqtt] to publish MQTT events") from None
            client = Client(callback_api_version=CallbackAPIVersion.VERSION2)
        else:
            client = self._factory()

        connected = Event()
        accepted = False

        def on_connect(client, userdata, flags, reason_code, properties):
            nonlocal accepted
            accepted = reason_code == 0
            connected.set()

        client.on_connect = on_connect
        loop_started = False
        try:
            client.connect_timeout = self._timeout
            if self._username is not None:
                client.username_pw_set(self._username, self._password)
            if self._tls:
                client.tls_set()
            if client.connect(self._host, self._port) != 0:
                raise MqttPublishError("MQTT connection failed")
            client.loop_start()
            loop_started = True
            if not connected.wait(self._timeout) or not accepted:
                raise MqttPublishError("MQTT connection was not accepted")
            info = client.publish(self._topic, event.to_json(indent=None), qos=1, retain=False)
            if info.rc != 0:
                raise MqttPublishError("MQTT publish failed")
            info.wait_for_publish(timeout=self._timeout)
            if not info.is_published():
                raise MqttPublishError("MQTT publish was not acknowledged")
        except MqttPublishError:
            raise
        except Exception:  # noqa: BLE001
            # Client exceptions can contain broker details or credentials.
            raise MqttPublishError("MQTT connection or publish failed") from None
        finally:
            with suppress(Exception):
                client.disconnect()
            if loop_started:
                with suppress(Exception):
                    client.loop_stop()
