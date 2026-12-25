"""Request ID tracing middleware, contextvar, and redacting structured log filter."""

from __future__ import annotations

import logging
import re
import uuid
from contextvars import ContextVar

REQUEST_ID_HEADER = "X-Request-ID"
_SAFE_REQUEST_ID_RE = re.compile(r"^[A-Za-z0-9_-]{8,64}$")
_current_request_id: ContextVar[str | None] = ContextVar("amadu_request_id", default=None)

_SENSITIVE_PATTERNS = re.compile(
    r"(?i)(password|passwd|secret|token|csrf|sessionid|api[_-]?key|document[_-]?number)"
    r"\s*[:=]\s*['\"]?([^\s,;'\"&]+)['\"]?"
)


def generate_request_id() -> str:
    return f"req_{uuid.uuid4().hex[:16]}"


def get_current_request_id() -> str | None:
    return _current_request_id.get()


class RequestIdFilter(logging.Filter):
    """Attach request_id to every log record and redact accidental sensitive tokens."""

    def filter(self, record: logging.LogRecord) -> bool:
        if not hasattr(record, "request_id") or not record.request_id:
            record.request_id = get_current_request_id() or "-"
        if record.args or isinstance(record.msg, str):
            try:
                formatted = record.getMessage()
            except (TypeError, ValueError):
                formatted = str(record.msg)
            redacted = _SENSITIVE_PATTERNS.sub(r"\1=[REDACTED]", formatted)
            if redacted != formatted:
                record.msg = redacted
                record.args = ()
        return True


class RequestIdMiddleware:
    """Assign a safe traceable request ID to every HTTP request and echo X-Request-ID."""

    def __init__(self, get_response) -> None:
        self.get_response = get_response

    def __call__(self, request):
        incoming = request.META.get("HTTP_X_REQUEST_ID", "").strip()
        # Accept incoming request ID only if safe format; otherwise generate a new one.
        request_id = incoming if _SAFE_REQUEST_ID_RE.match(incoming) else generate_request_id()
        request.request_id = request_id
        token = _current_request_id.set(request_id)
        try:
            response = self.get_response(request)
            response[REQUEST_ID_HEADER] = request_id
            return response
        finally:
            _current_request_id.reset(token)
