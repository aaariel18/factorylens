import json
from pathlib import Path

from factorylens.events import EventType, Evidence, MachineEvent


def _validate_schema(data: dict, schema: dict) -> list[str]:
    errors = []
    # Check required fields
    for req in schema.get("required", []):
        if req not in data:
            errors.append(f"Missing required field: {req}")

    if (
        "schema_version" in data
        and schema.get("properties", {}).get("schema_version", {}).get("const")
        and data["schema_version"] != schema["properties"]["schema_version"]["const"]
    ):
        errors.append(f"Invalid schema_version: {data['schema_version']}")

    if "machine" in data and isinstance(data["machine"], dict):
        for req in schema["properties"]["machine"].get("required", []):
            if req not in data["machine"]:
                errors.append(f"Missing machine field: {req}")

    if "event" in data and isinstance(data["event"], dict):
        for req in schema["properties"]["event"].get("required", []):
            if req not in data["event"]:
                errors.append(f"Missing event field: {req}")

    if "evidence" in data and isinstance(data["evidence"], list):
        item_schema = schema["properties"]["evidence"].get("items", {})
        for idx, ev in enumerate(data["evidence"]):
            if isinstance(ev, dict):
                for req in item_schema.get("required", []):
                    if req not in ev:
                        errors.append(f"Missing evidence[{idx}] field: {req}")
    return errors


def test_open_machine_event_schema_valid() -> None:
    schema_path = Path(__file__).resolve().parent.parent / "schemas" / "open-machine-event-0.1.schema.json"
    assert schema_path.is_file()

    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    assert schema["title"] == "OpenMachineEvent"

    event = MachineEvent(
        event_type=EventType.MACHINE_CYCLE_STARTED,
        machine_id="cnc-03",
        machine_type="cnc_milling",
        job={"material": "S45C", "process": "finishing"},
        data={"trigger_source": "modbus"},
        evidence=(
            Evidence(
                kind="snapshot",
                uri="file:///data/jobs/job-001/start.jpg",
                media_type="image/jpeg",
                sha256=None,
            ),
            Evidence(
                kind="video",
                uri="file:///data/jobs/job-001/cycle.mp4",
                media_type="video/mp4",
                sha256="abc123def456",
            ),
        ),
    )
    payload = event.to_dict()
    errors = _validate_schema(payload, schema)
    assert not errors, f"Schema validation failed: {errors}"


def test_open_machine_event_schema_invalid() -> None:
    schema_path = Path(__file__).resolve().parent.parent / "schemas" / "open-machine-event-0.1.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    # Missing machine id
    invalid_payload = {
        "schema_version": "0.1",
        "machine": {"type": "cnc_milling"},
        "event": {"type": "machine_cycle_started", "timestamp": "2026-09-05T02:14:22+00:00"},
    }
    errors = _validate_schema(invalid_payload, schema)
    assert any("machine field: id" in err for err in errors)

    # Missing event type
    invalid_payload2 = {
        "schema_version": "0.1",
        "machine": {"id": "cnc-01", "type": "cnc_milling"},
        "event": {"timestamp": "2026-09-05T02:14:22+00:00"},
    }
    errors2 = _validate_schema(invalid_payload2, schema)
    assert any("event field: type" in err for err in errors2)
