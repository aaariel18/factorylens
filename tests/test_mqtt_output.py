import json

import pytest

from factorylens.events import EventType, MachineEvent
from factorylens.outputs.mqtt import MqttEventPublisher, MqttPublishError


class FakeInfo:
    rc = 0

    def __init__(self, acknowledged=True):
        self.acknowledged = acknowledged
        self.timeout = None

    def wait_for_publish(self, timeout):
        self.timeout = timeout

    def is_published(self):
        return self.acknowledged


class FakeClient:
    def __init__(self, *, accepted=True, acknowledged=True, fail=False):
        self.accepted = accepted
        self.info = FakeInfo(acknowledged)
        self.fail = fail
        self.calls = []
        self.on_connect = None

    def username_pw_set(self, username, password):
        self.calls.append(("auth", username, password))

    def tls_set(self):
        self.calls.append(("tls",))

    def connect(self, host, port):
        self.calls.append(("connect", host, port))
        if self.fail:
            raise OSError("sensitive broker details")
        return 0

    def loop_start(self):
        self.calls.append(("start",))
        self.on_connect(self, None, None, 0 if self.accepted else 1, None)

    def publish(self, topic, payload, qos, retain):
        self.calls.append(("publish", topic, payload, qos, retain))
        return self.info

    def disconnect(self):
        self.calls.append(("disconnect",))

    def loop_stop(self):
        self.calls.append(("stop",))


def event():
    return MachineEvent(event_type=EventType.MACHINE_CYCLE_FINISHED, machine_id="demo-01")


def test_publishes_existing_schema_with_ack_and_tls():
    client = FakeClient()
    item = event()
    publisher = MqttEventPublisher(
        "mqtts://demo%40user:example@localhost", "factory/demo/events",
        timeout=2, client_factory=lambda: client,
    )
    publisher.publish(item)
    assert client.calls[0] == ("auth", "demo@user", "example")
    assert ("tls",) in client.calls
    assert ("connect", "localhost", 8883) in client.calls
    published = next(c for c in client.calls if c[0] == "publish")
    assert published[1] == "factory/demo/events"
    assert json.loads(published[2]) == json.loads(item.to_json())
    assert published[3:] == (1, False)
    assert client.info.timeout == 2
    assert client.calls[-2:] == [("disconnect",), ("stop",)]


@pytest.mark.parametrize("options", [{"accepted": False}, {"acknowledged": False}, {"fail": True}])
def test_failures_are_reported_without_broker_details(options):
    client = FakeClient(**options)
    publisher = MqttEventPublisher(
        "mqtts://user:secret@localhost", "factory/demo", client_factory=lambda: client
    )
    with pytest.raises(MqttPublishError) as exc:
        publisher.publish(event())
    assert "secret" not in str(exc.value)
    assert "sensitive" not in str(exc.value)
    assert client.calls[-1] in {("disconnect",), ("stop",)}


@pytest.mark.parametrize("url", ["http://localhost", "mqtt://", "mqtt://host:99999",
                                  "mqtt://host/path", "mqtt://host?secret=x",
                                  "mqtt://user:secret@localhost"])
def test_invalid_broker_url(url):
    with pytest.raises(ValueError, match="Invalid MQTT broker URL"):
        MqttEventPublisher(url, "factory/demo")


@pytest.mark.parametrize("topic", ["", "factory/+", "factory/#", "factory/\x00"])
def test_invalid_publish_topic(topic):
    with pytest.raises(ValueError, match="Invalid MQTT publish topic"):
        MqttEventPublisher("mqtt://localhost", topic)
