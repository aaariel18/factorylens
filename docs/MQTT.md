# MQTT Event Output Adapter

FactoryLens provides an optional MQTT event output adapter (`MqttEventPublisher`) allowing edge instances and vision pipelines to publish serialized `MachineEvent` payloads to any standard MQTT broker (such as Eclipse Mosquitto, EMQX, or HiveMQ) without requiring access to CNC controllers or machine PLCs.

## Installation

Install FactoryLens with the optional `mqtt` extra:

```bash
pip install "factorylens[mqtt]"
```

## Quickstart: Local Mosquitto Broker

### 1. Run a Local Broker

Using Docker to start a local Mosquitto broker:

```bash
docker run -d --name mosquitto -p 1883:1883 eclipse-mosquitto:2.0
```

### 2. Publish Machine Events

```python
from factorylens import EventType, MachineEvent, MqttEventPublisher

# Initialize publisher pointing to local broker
publisher = MqttEventPublisher(
    host="localhost",
    port=1883,
    topic="factory/cnc/events",
    qos=1,
)

# Create a machine cycle event
event = MachineEvent(
    event_type=EventType.MACHINE_CYCLE_STARTED,
    machine_id="cnc-mill-01",
    machine_type="cnc_milling",
    job={"job_id": "job-102", "material": "SS400"},
    data={"spindle_speed_rpm": 2400},
)

# Publish serialized event
result = publisher.publish(event)
print(f"Published to {result.topic} (QoS {result.qos}, {result.payload_size} bytes)")
```

### 3. Subscribe & Verify

You can verify the published event in another terminal:

```bash
mosquitto_sub -h localhost -t "factory/cnc/events"
```

The received payload adheres to the Open Machine Event 0.1 schema:

```json
{
  "event": {
    "type": "machine_cycle_started",
    "timestamp": "2026-09-16T04:50:00+00:00"
  },
  "machine": {
    "id": "cnc-mill-01",
    "type": "cnc_milling"
  },
  "job": {
    "job_id": "job-102",
    "material": "SS400"
  },
  "data": {
    "spindle_speed_rpm": 2400
  },
  "evidence": [],
  "schema_version": "0.1"
}
```

## Security & Best Practices

- **Never Log Secrets**: The publisher's `__repr__` automatically masks credentials and displays only the broker host/port and topic.
- **Connection Isolation**: For unit tests, supply a mock or test-double client via `MqttEventPublisher(..., client=mock_client)` to avoid network calls.
- **Failure Transparency**: Any broker rejections, network drops, or disconnection errors surface clearly as `MqttPublishError`.
