# Webhook event output

`WebhookEventPublisher` POSTs serialized `MachineEvent.to_dict()` payloads as JSON
to an HTTP(S) webhook. It is an observability output only: no machine control,
no auth framework, no persistent queue.

## Minimal usage

```python
from factorylens.events import EventType, MachineEvent
from factorylens.webhook import WebhookEventPublisher

publisher = WebhookEventPublisher(
    "https://example.com/hooks/factory",
    timeout_seconds=5.0,
    headers={"Authorization": "Bearer <token>"},
)

event = MachineEvent(
    event_type=EventType.MACHINE_CYCLE_STARTED,
    machine_id="cnc-03",
    machine_type="cnc_milling",
)
publisher.publish(event)
```

See `examples/cnc/publish_webhook.py` for a runnable version.

## HTTP client dependency

The client is optional:

- pass `client=requests` or `client=requests.Session()` to use `requests`;
- omit `client` to auto-use `requests` when installed, otherwise a stdlib
  `urllib` fallback with the same `post(url, *, json, headers, timeout)` shape;
- pass any test double with that `post()` signature to avoid real network in CI.

## Retry and error behavior

There are deliberately **no automatic retries and no delivery queue**.
On failure the publisher raises and the caller decides what to do
(drop, log, retry with backoff, forward to a queue owned elsewhere):

- `WebhookConfigError` — bad URL (must be absolute `http(s)`), bad timeout
  (finite number `> 0`), or bad headers (non-empty `str -> str` mapping).
- `WebhookDeliveryError` — connection failure or non-2xx response.
  The message includes the redacted URL and status code only.
- `WebhookTimeoutError` — the POST exceeded `timeout_seconds`, including
  `requests`-style timeout exceptions detected by class/module name so
  `requests` never needs to be imported.

All three subclass `WebhookError`, so `except WebhookError` catches every
webhook failure. A suggested retry pattern is a small bounded loop with
exponential backoff around `publish()`; keep the loop in the caller, not in
this adapter.

## Secret handling

- Static headers (for example `Authorization: Bearer <token>`) are sent on
  every POST with `Content-Type: application/json`.
- `repr(publisher)` shows only the redacted URL, timeout, and header *names*.
- Exception messages never include header values; URLs with userinfo are
  redacted to `***:***@host` via `redact_webhook_url`.
- Prefer environment variables for tokens so they stay out of shell history
  and logs.
