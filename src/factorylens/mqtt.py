from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Protocol, runtime_checkable

from .events import MachineEvent


class MqttError(Exception):
    """Base exception for all FactoryLens MQTT adapter failures."""


class MqttConfigError(MqttError):
    """Raised when broker configuration (host, port, topic, qos) is invalid."""


class MqttPublishError(MqttError):
    """Raised when publishing a MachineEvent to an MQTT broker fails."""


class MqttDependencyError(MqttError):
    """Raised when MQTT functionality is invoked without an MQTT library installed."""


@dataclass(frozen=True, slots=True)
class MqttPublishResult:
    """Outcome of a successful MQTT publish."""

    topic: str
    qos: int
    payload_size: int
    retained: bool = False


@runtime_checkable
class MqttClientProtocol(Protocol):
    """Minimal protocol expected of an MQTT client instance."""

    def publish(
        self,
        topic: str,
        payload: str | bytes,
        qos: int = ...,
        retain: bool = ...,
    ) -> Any: ...


def _safe_broker_repr(host: str, port: int) -> str:
    return f"{host}:{port}"


class MqttEventPublisher:
    """Publishes serialized :class:`~factorylens.events.MachineEvent` records over MQTT.

    Keeps MQTT client libraries optional; accepts an injected client (e.g. a mocked
    client for testing or a pre-configured paho-mqtt client) or lazily resolves
    `paho.mqtt.client` if installed.
    """

    def __init__(
        self,
        host: str = "localhost",
        port: int = 1883,
        topic: str = "factorylens/events",
        *,
        qos: int = 1,
        retain: bool = False,
        username: str | None = None,
        password: str | None = None,
        client_id: str | None = None,
        client: Any | None = None,
    ) -> None:
        if not host or not isinstance(host, str) or not host.strip():
            raise MqttConfigError("MQTT broker host must be a non-empty string.")
        if not isinstance(port, int) or port < 1 or port > 65535:
            raise MqttConfigError(f"MQTT port must be an integer between 1 and 65535, got {port!r}.")
        if not topic or not isinstance(topic, str) or not topic.strip():
            raise MqttConfigError("MQTT topic must be a non-empty string.")
        if qos not in (0, 1, 2):
            raise MqttConfigError(f"MQTT QoS must be 0, 1, or 2, got {qos!r}.")

        self._host = host.strip()
        self._port = port
        self._topic = topic.strip()
        self._qos = qos
        self._retain = bool(retain)
        self._username = username
        self._password = password
        self._client_id = client_id
        self._client = client

    @property
    def host(self) -> str:
        return self._host

    @property
    def port(self) -> int:
        return self._port

    @property
    def topic(self) -> str:
        return self._topic

    @property
    def qos(self) -> int:
        return self._qos

    @property
    def retain(self) -> bool:
        return self._retain

    @property
    def safe_broker(self) -> str:
        return _safe_broker_repr(self._host, self._port)

    def _get_client(self) -> Any:
        if self._client is not None:
            return self._client

        try:
            import paho.mqtt.client as paho_mqtt  # type: ignore[import-untyped]
        except ImportError as exc:
            raise MqttDependencyError(
                "paho-mqtt is required for MQTT publishing when no custom client is provided. "
                "Install it with 'pip install paho-mqtt'."
            ) from exc

        # Initialize paho client
        client_kwargs = {}
        if self._client_id:
            client_kwargs["client_id"] = self._client_id
        client = paho_mqtt.Client(**client_kwargs)
        if self._username is not None:
            client.username_pw_set(self._username, self._password)
        try:
            client.connect(self._host, self._port, keepalive=60)
        except Exception as exc:
            raise MqttPublishError(
                f"Failed to connect to MQTT broker {self.safe_broker}: {exc}"
            ) from exc

        self._client = client
        return client

    def publish(self, event: MachineEvent) -> MqttPublishResult:
        """Publish a MachineEvent to the configured broker and topic."""
        if not isinstance(event, MachineEvent):
            raise TypeError(f"Expected MachineEvent, got {type(event).__name__}")

        payload = json.dumps(event.to_dict(), ensure_ascii=False)
        client = self._get_client()

        try:
            result = client.publish(
                self._topic,
                payload=payload,
                qos=self._qos,
                retain=self._retain,
            )
            # paho-mqtt returns an MQTTMessageInfo object with rc and wait_for_publish
            rc = getattr(result, "rc", 0)
            if rc is not None and rc != 0:
                raise MqttPublishError(
                    f"MQTT broker {self.safe_broker} rejected publish to topic {self._topic!r} (rc={rc})"
                )
        except MqttError:
            raise
        except Exception as exc:
            raise MqttPublishError(
                f"Failed to publish MachineEvent to MQTT broker {self.safe_broker} on topic {self._topic!r}: {exc}"
            ) from exc

        return MqttPublishResult(
            topic=self._topic,
            qos=self._qos,
            payload_size=len(payload.encode("utf-8")),
            retained=self._retain,
        )

    def __repr__(self) -> str:
        has_auth = self._username is not None or self._password is not None
        return (
            f"MqttEventPublisher(broker={self.safe_broker!r}, "
            f"topic={self._topic!r}, qos={self._qos}, retain={self._retain}, "
            f"authenticated={has_auth})"
        )
