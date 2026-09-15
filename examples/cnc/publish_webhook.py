"""Minimal webhook output example: POST one MachineEvent as JSON.

No real network is used by default; this script publishes through an
injected fake client. To send to a real endpoint, replace ``FakeClient``
with ``requests`` (``WebhookEventPublisher(url, client=requests)``) or omit
``client`` and install ``requests``.
"""

from __future__ import annotations

import os
from typing import Any

from factorylens.events import EventType, MachineEvent
from factorylens.webhook import WebhookEventPublisher


class FakeClient:
    """Stdout double with a requests-compatible post() signature."""

    def post(
        self,
        url: str,
        *,
        json: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
        timeout: float | None = None,
    ) -> Any:
        print(f"POST {url} (timeout={timeout}s)")
        print(f"headers: {sorted((headers or {}).keys())} (values redacted)")
        print(f"event type: {(json or {}).get('event', {}).get('type')}")

        class _Response:
            status_code = 200

        return _Response()


def main() -> int:
    url = os.environ.get("FACTORYLENS_WEBHOOK_URL", "https://example.com/hooks/factory")
    token = os.environ.get("FACTORYLENS_WEBHOOK_TOKEN", "demo-token-not-a-secret")
    publisher = WebhookEventPublisher(
        url,
        timeout_seconds=5.0,
        headers={"Authorization": f"Bearer {token}"},
        client=FakeClient(),
    )
    event = MachineEvent(
        event_type=EventType.MACHINE_CYCLE_STARTED,
        machine_id="cnc-03",
        machine_type="cnc_milling",
        job={"material": "S45C", "process": "finishing"},
    )
    result = publisher.publish(event)
    print(f"delivered to {result.url}: HTTP {result.status_code}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
