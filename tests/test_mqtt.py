from __future__ import annotations

import json
from typing import Any
from unittest.mock import patch

import pytest

from factorylens.events import EventType, MachineEvent
from factorylens.mqtt import (
    MqttConfigError,
    MqttDependencyError,
    MqttError,
    MqttEventPublisher,
    MqttPublishError,
    MqttPublishResult,
)


class FakeMqttResponse:
    def __init__(self, rc: int = 0) -> None:
        self.rc = rc


class FakeMqttClient:
    """Mock client for MQTT publish testing without network access."""

    def __init__(self, rc: int = 0, raise_on_publish: Exception | None = None) -> None:
        self.rc = rc
        self.raise_on_publish = raise_on_publish
        self.calls: list[dict[str, Any]] = []

    def publish(
        self,
        topic: str,
        payload: str | bytes,
        qos: int = 1,
        retain: bool = False,
    ) -> FakeMqttResponse:
        if self.raise_on_publish:
            raise self.raise_on_publish
        self.calls.append(
            {
                "topic": topic,
                "payload": payload,
                "qos": qos,
                "retain": retain,
            }
        )
        return FakeMqttResponse(self.rc)


def make_event() -> MachineEvent:
    return MachineEvent(
        event_type=EventType.MACHINE_CYCLE_STARTED,
        machine_id="cnc-mill-01",
        machine_type="cnc_milling",
        job={"job_id": "job-101", "material": "SS400"},
        data={"spindle_rpm": 3200},
    )


def test_publish_delivers_serialized_machine_event() -> None:
    fake_client = FakeMqttClient()
    publisher = MqttEventPublisher(
        host="mqtt.local",
        port=1883,
        topic="factory/machines/events",
        qos=1,
        retain=True,
        client=fake_client,
    )
    event = make_event()

    result = publisher.publish(event)

    assert isinstance(result, MqttPublishResult)
    assert result.topic == "factory/machines/events"
    assert result.qos == 1
    assert result.retained is True
    assert result.payload_size > 0

    assert len(fake_client.calls) == 1
    call = fake_client.calls[0]
    assert call["topic"] == "factory/machines/events"
    assert call["qos"] == 1
    assert call["retain"] is True

    parsed_payload = json.loads(call["payload"])
    assert parsed_payload == json.loads(event.to_json())
    assert parsed_payload["machine"]["id"] == "cnc-mill-01"
    assert parsed_payload["job"]["material"] == "SS400"


def test_invalid_config_raises_mqtt_config_error() -> None:
    fake_client = FakeMqttClient()

    with pytest.raises(MqttConfigError, match="host"):
        MqttEventPublisher(host="", client=fake_client)

    with pytest.raises(MqttConfigError, match="port"):
        MqttEventPublisher(port=0, client=fake_client)

    with pytest.raises(MqttConfigError, match="port"):
        MqttEventPublisher(port=70000, client=fake_client)

    with pytest.raises(MqttConfigError, match="topic"):
        MqttEventPublisher(topic="   ", client=fake_client)

    with pytest.raises(MqttConfigError, match="QoS"):
        MqttEventPublisher(qos=3, client=fake_client)


def test_broker_rejection_surfaces_publish_error() -> None:
    fake_client = FakeMqttClient(rc=5)  # e.g., Connection/Auth Refused
    publisher = MqttEventPublisher(
        host="broker.local",
        topic="test/topic",
        client=fake_client,
    )
    with pytest.raises(MqttPublishError, match="rejected publish.*rc=5"):
        publisher.publish(make_event())


def test_client_exception_surfaces_publish_error() -> None:
    fake_client = FakeMqttClient(raise_on_publish=ConnectionResetError("broker closed pipe"))
    publisher = MqttEventPublisher(
        host="broker.local",
        topic="test/topic",
        client=fake_client,
    )
    with pytest.raises(MqttPublishError, match="broker closed pipe"):
        publisher.publish(make_event())


def test_credentials_never_exposed_in_repr() -> None:
    secret_pass = "super-secret-pass-99"
    secret_user = "operator-token"
    publisher = MqttEventPublisher(
        host="broker.local",
        port=8883,
        topic="secure/events",
        username=secret_user,
        password=secret_pass,
        client=FakeMqttClient(),
    )
    repr_str = repr(publisher)
    assert secret_pass not in repr_str
    assert secret_user not in repr_str
    assert "authenticated=True" in repr_str
    assert "broker.local:8883" in repr_str


def test_missing_paho_dependency_raises_clear_error() -> None:
    publisher = MqttEventPublisher(host="broker.local")
    with patch.dict("sys.modules", {"paho": None, "paho.mqtt": None, "paho.mqtt.client": None}):
        with pytest.raises(MqttDependencyError, match="paho-mqtt is required"):
            publisher.publish(make_event())


def test_non_machine_event_raises_type_error() -> None:
    publisher = MqttEventPublisher(client=FakeMqttClient())
    with pytest.raises(TypeError, match="Expected MachineEvent"):
        publisher.publish({"not": "a MachineEvent"})  # type: ignore[arg-type]


def test_error_hierarchy() -> None:
    assert issubclass(MqttConfigError, MqttError)
    assert issubclass(MqttPublishError, MqttError)
    assert issubclass(MqttDependencyError, MqttError)
