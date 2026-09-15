from __future__ import annotations

import json
import math
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Protocol
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit, urlunsplit
from urllib.request import Request, urlopen

from .events import MachineEvent


class WebhookError(Exception):
    """Base error for webhook event delivery."""


class WebhookConfigError(WebhookError, ValueError):
    """Raised when the webhook target URL, timeout, or headers are invalid."""


class WebhookDeliveryError(WebhookError):
    """Raised when the webhook endpoint returns a non-2xx status or is unreachable."""


class WebhookTimeoutError(WebhookError):
    """Raised when the webhook POST exceeds the configured timeout."""


@dataclass(frozen=True, slots=True)
class WebhookResult:
    """Outcome of a successful webhook POST."""

    url: str
    status_code: int


class WebhookHttpResponse(Protocol):
    status_code: int


class WebhookHttpClient(Protocol):
    """Minimal POST interface, compatible with ``requests`` and test doubles."""

    def post(
        self,
        url: str,
        *,
        json: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
        timeout: float | None = None,
    ) -> WebhookHttpResponse: ...


@dataclass(frozen=True, slots=True)
class _UrllibResponse:
    status_code: int


class _TimeoutSignal(Exception):
    pass


class _ConnectionSignal(Exception):
    pass


def _encode_payload(payload: dict[str, Any]) -> bytes:
    return json.dumps(payload, ensure_ascii=False).encode("utf-8")


class _UrllibWebhookClient:
    """Stdlib fallback so the webhook adapter works without extra dependencies."""

    def post(
        self,
        url: str,
        *,
        json: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
        timeout: float | None = None,
    ) -> _UrllibResponse:
        body = _encode_payload(json or {})
        request = Request(
            url,
            data=body,
            headers={"Content-Type": "application/json", **(headers or {})},
            method="POST",
        )
        try:
            with urlopen(request, timeout=timeout) as response:
                return _UrllibResponse(status_code=int(response.status))
        except HTTPError as exc:
            # HTTPError is raised for non-2xx; surface it as a status, not a crash.
            return _UrllibResponse(status_code=int(exc.code))
        except TimeoutError as exc:
            raise _TimeoutSignal from exc
        except URLError as exc:
            if isinstance(exc.reason, TimeoutError):
                raise _TimeoutSignal from exc
            raise _ConnectionSignal(str(exc.reason)) from exc


def redact_webhook_url(url: str) -> str:
    """Remove userinfo credentials from an http(s) URL before logging."""

    parsed = urlsplit(url)
    if parsed.scheme.lower() not in {"http", "https"}:
        return url
    hostname = parsed.hostname or ""
    if parsed.port is not None:
        hostname = f"{hostname}:{parsed.port}"
    netloc = hostname
    if parsed.username is not None or parsed.password is not None:
        netloc = f"***:***@{hostname}" if hostname else "***:***"
    return urlunsplit((parsed.scheme, netloc, parsed.path, parsed.query, parsed.fragment))


def _validate_url(url: str) -> str:
    if not url or not url.strip():
        raise WebhookConfigError("webhook URL must not be empty")
    parsed = urlsplit(url.strip())
    if parsed.scheme.lower() not in {"http", "https"} or not parsed.hostname:
        raise WebhookConfigError(
            "webhook URL must be an absolute http(s) URL, "
            f"got: {redact_webhook_url(url)}"
        )
    return url.strip()


def _validate_timeout(timeout_seconds: float) -> float:
    try:
        timeout = float(timeout_seconds)
    except (TypeError, ValueError) as exc:
        raise WebhookConfigError("timeout_seconds must be a number > 0") from exc
    if not timeout > 0 or math.isnan(timeout) or math.isinf(timeout):
        raise WebhookConfigError("timeout_seconds must be a finite number > 0")
    return timeout


def _validate_headers(headers: Mapping[str, str] | None) -> dict[str, str]:
    if headers is None:
        return {}
    try:
        items = dict(headers)
    except (TypeError, ValueError) as exc:
        raise WebhookConfigError("headers must be a mapping of str -> str") from exc
    for key, value in items.items():
        if not isinstance(key, str) or not key.strip():
            raise WebhookConfigError("header names must be non-empty strings")
        if not isinstance(value, str):
            raise WebhookConfigError(f"header {key!r} value must be a string")
    return dict(items)


def _resolve_default_client() -> Any:
    try:
        import requests  # type: ignore[import-not-found]
    except ImportError:
        return _UrllibWebhookClient()
    return requests


class WebhookEventPublisher:
    """POST serialized :class:`MachineEvent` payloads to an HTTP webhook.

    The HTTP client is optional: when ``client`` is omitted the adapter uses
    ``requests`` if installed, otherwise a stdlib ``urllib`` fallback. Pass a
    fake client with a ``post(url, *, json, headers, timeout)`` method to avoid
    real network access in tests.

    No automatic retries or persistent queuing are performed. On failure the
    caller gets :class:`WebhookDeliveryError` (non-2xx / connection errors) or
    :class:`WebhookTimeoutError` and decides whether to retry. Header *values*
    are never included in ``repr`` output or exception messages.
    """

    def __init__(
        self,
        url: str,
        *,
        timeout_seconds: float = 5.0,
        headers: Mapping[str, str] | None = None,
        client: WebhookHttpClient | None = None,
    ) -> None:
        self.url = _validate_url(url)
        self.safe_url = redact_webhook_url(self.url)
        self.timeout_seconds = _validate_timeout(timeout_seconds)
        self._headers = _validate_headers(headers)
        self._client = client if client is not None else _resolve_default_client()

    @property
    def headers(self) -> dict[str, str]:
        return dict(self._headers)

    @property
    def header_names(self) -> tuple[str, ...]:
        return tuple(self._headers)

    @property
    def client(self) -> WebhookHttpClient:
        return self._client

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(url={self.safe_url!r}, "
            f"timeout_seconds={self.timeout_seconds!r}, "
            f"headers={self.header_names!r})"
        )

    def publish(self, event: MachineEvent) -> WebhookResult:
        """POST ``event.to_dict()`` as JSON. Raises on non-2xx/timeout."""
        return self.publish_dict(event.to_dict())

    def publish_dict(self, payload: dict[str, Any]) -> WebhookResult:
        outgoing = {"Content-Type": "application/json", **self._headers}
        try:
            response = self._client.post(
                self.url,
                json=dict(payload),
                headers=dict(outgoing),
                timeout=self.timeout_seconds,
            )
        except _TimeoutSignal as exc:
            raise WebhookTimeoutError(
                f"webhook POST timed out after {self.timeout_seconds}s: {self.safe_url}"
            ) from exc
        except _ConnectionSignal as exc:
            raise WebhookDeliveryError(
                f"webhook POST failed for {self.safe_url}: {exc}"
            ) from exc
        except TimeoutError as exc:
            raise WebhookTimeoutError(
                f"webhook POST timed out after {self.timeout_seconds}s: {self.safe_url}"
            ) from exc
        except WebhookError:
            raise
        except Exception as exc:
            # requests-style clients raise requests.exceptions.Timeout /
            # ConnectionError; classify by name without importing requests.
            name = type(exc).__name__.lower()
            module = type(exc).__module__.lower()
            if "timeout" in name or "timeout" in module:
                raise WebhookTimeoutError(
                    f"webhook POST timed out after {self.timeout_seconds}s: {self.safe_url}"
                ) from exc
            raise WebhookDeliveryError(
                f"webhook POST failed for {self.safe_url}: {type(exc).__name__}"
            ) from exc

        status = int(getattr(response, "status_code", 0) or 0)
        if not 200 <= status <= 299:
            raise WebhookDeliveryError(
                f"webhook POST to {self.safe_url} returned status {status}"
            )
        return WebhookResult(url=self.safe_url, status_code=status)
