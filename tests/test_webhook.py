from __future__ import annotations

from typing import Any

import pytest

from factorylens.events import EventType, MachineEvent
from factorylens.webhook import (
    WebhookConfigError,
    WebhookDeliveryError,
    WebhookError,
    WebhookEventPublisher,
    WebhookTimeoutError,
    _UrllibWebhookClient,
    redact_webhook_url,
)


class FakeResponse:
    def __init__(self, status_code: int = 200) -> None:
        self.status_code = status_code


class FakeClient:
    """Test double with a requests-compatible post() signature; no network."""

    def __init__(self, status_code: int = 200) -> None:
        self.status_code = status_code
        self.calls: list[dict[str, Any]] = []

    def post(
        self,
        url: str,
        *,
        json: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
        timeout: float | None = None,
    ) -> FakeResponse:
        self.calls.append(
            {"url": url, "json": dict(json or {}), "headers": dict(headers or {})}
        )
        self.calls[-1]["timeout"] = timeout
        return FakeResponse(self.status_code)


class TimeoutClient:
    def post(self, url: str, **kwargs: Any) -> FakeResponse:
        raise TimeoutError("timed out")


class ConnectFailClient:
    def post(self, url: str, **kwargs: Any) -> FakeResponse:
        raise ConnectionError("refused")


class FakeRequestsTimeout(Exception):
    """Name contains 'timeout' so the adapter classifies it like requests.Timeout."""


FakeRequestsTimeout.__module__ = "requests.exceptions"


class RequestsTimeoutClient:
    def post(self, url: str, **kwargs: Any) -> FakeResponse:
        raise FakeRequestsTimeout("read timed out")


def make_event() -> MachineEvent:
    return MachineEvent(
        event_type=EventType.MACHINE_CYCLE_STARTED,
        machine_id="cnc-03",
        machine_type="cnc_milling",
        job={"material": "S45C", "process": "finishing"},
    )


def test_publish_posts_event_dict_as_json() -> None:
    client = FakeClient()
    publisher = WebhookEventPublisher(
        "https://example.com/hooks/factory",
        timeout_seconds=2.5,
        headers={"Authorization": "Bearer secret-token-123"},
        client=client,
    )
    event = make_event()

    result = publisher.publish(event)

    assert result.status_code == 200
    assert len(client.calls) == 1
    call = client.calls[0]
    assert call["url"] == "https://example.com/hooks/factory"
    assert call["json"] == event.to_dict()
    assert call["headers"]["Content-Type"] == "application/json"
    assert call["headers"]["Authorization"] == "Bearer secret-token-123"
    assert call["timeout"] == 2.5


def test_non_2xx_raises_delivery_error_without_secrets() -> None:
    secret = "super-secret-token"
    publisher = WebhookEventPublisher(
        "https://example.com/hooks/factory",
        headers={"Authorization": f"Bearer {secret}"},
        client=FakeClient(status_code=500),
    )
    with pytest.raises(WebhookDeliveryError, match="500"):
        publisher.publish(make_event())
    try:
        publisher.publish(make_event())
    except WebhookDeliveryError as exc:
        assert secret not in str(exc)
        assert secret not in repr(exc)


def test_timeout_clients_raise_timeout_error() -> None:
    for client in (TimeoutClient(), RequestsTimeoutClient()):
        publisher = WebhookEventPublisher(
            "https://example.com/hooks/factory", client=client
        )
        with pytest.raises(WebhookTimeoutError, match="timed out"):
            publisher.publish(make_event())


def test_connection_failure_raises_delivery_error() -> None:
    publisher = WebhookEventPublisher(
        "https://example.com/hooks/factory", client=ConnectFailClient()
    )
    with pytest.raises(WebhookDeliveryError):
        publisher.publish(make_event())


def test_repr_and_errors_never_expose_header_values() -> None:
    secret = "hidden-bearer-xyz"
    publisher = WebhookEventPublisher(
        "https://example.com/hooks/factory",
        headers={"Authorization": f"Bearer {secret}", "X-Shop": "demo"},
        client=FakeClient(),
    )
    assert secret not in repr(publisher)
    assert "Authorization" in repr(publisher)


def test_invalid_url_and_timeout_rejected() -> None:
    with pytest.raises(WebhookConfigError):
        WebhookEventPublisher("", client=FakeClient())
    with pytest.raises(WebhookConfigError):
        WebhookEventPublisher("ftp://example.com/hook", client=FakeClient())
    with pytest.raises(WebhookConfigError):
        WebhookEventPublisher(
            "https://example.com/hook", timeout_seconds=0, client=FakeClient()
        )
    with pytest.raises(WebhookConfigError):
        WebhookEventPublisher(
            "https://example.com/hook", timeout_seconds=-1, client=FakeClient()
        )


def test_invalid_headers_rejected() -> None:
    with pytest.raises(WebhookConfigError):
        WebhookEventPublisher(
            "https://example.com/hook",
            headers={"Authorization": 123},  # type: ignore[dict-item]
            client=FakeClient(),
        )


def test_errors_share_base_type() -> None:
    assert issubclass(WebhookDeliveryError, WebhookError)
    assert issubclass(WebhookTimeoutError, WebhookError)
    assert issubclass(WebhookConfigError, WebhookError)


def test_redact_webhook_url() -> None:
    assert (
        redact_webhook_url("https://user:pass@example.com/hook")
        == "https://***:***@example.com/hook"
    )
    assert (
        redact_webhook_url("https://example.com/hook") == "https://example.com/hook"
    )


def test_default_client_needs_no_third_party_dependency() -> None:
    publisher = WebhookEventPublisher("https://example.com/hook")
    # Either requests (if installed) or the stdlib urllib fallback.
    assert hasattr(publisher.client, "post")
    assert isinstance(publisher.client, _UrllibWebhookClient) or type(
        publisher.client
    ).__module__.startswith("requests")
