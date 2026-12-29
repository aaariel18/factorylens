# MQTT event output

Install the optional integration with `python -m pip install -e ".[mqtt]"`.
The core package does not require an MQTT client.

For a local test broker, publish a synthetic event explicitly

```python
from factorylens.events import EventType, MachineEvent
from factorylens.outputs.mqtt import MqttEventPublisher, MqttPublishError

event = MachineEvent(event_type=EventType.MACHINE_CYCLE_FINISHED, machine_id="demo-01")
publisher = MqttEventPublisher("mqtt://127.0.0.1:1883", "factory/demo/events")
try:
    publisher.publish(event)
except MqttPublishError:
    print("Event delivery was not confirmed; inspect the broker before retrying.")
```

The payload is the existing `MachineEvent` JSON. The publisher requests QoS 1
and waits for acknowledgement. An unconfirmed result may still have reached
the broker, so callers must decide how to reconcile or deduplicate before
retrying. No machine commands are sent. The topic and broker URL are
configurable. Use `mqtts://` with the system trust store for TLS and manage
credentials outside source code. URL user information requires `mqtts://`
and must not be printed or committed. No broker connection is made until `publish`
is called.

Tests use a fake client and need no broker or network.
