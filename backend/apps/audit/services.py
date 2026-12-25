"""Tier-1 append-only audit logging service with sensitive-key redaction."""

from __future__ import annotations

import ipaddress

from apps.audit.models import AuditLog

_REDACTED_KEYS = frozenset(
    {
        "password",
        "passwd",
        "token",
        "csrf",
        "csrftoken",
        "session",
        "sessionid",
        "secret",
        "api_key",
        "document_number",
    }
)


def sanitize_metadata(metadata: dict | None) -> dict:
    """Recursively strip or redact sensitive keys before writing to AuditLog."""
    if not metadata:
        return {}
    cleaned: dict = {}
    for key, value in metadata.items():
        if key.lower() in _REDACTED_KEYS or any(bad in key.lower() for bad in _REDACTED_KEYS):
            cleaned[key] = "[REDACTED]"
        elif isinstance(value, dict):
            cleaned[key] = sanitize_metadata(value)
        elif isinstance(value, (list, tuple)):
            cleaned[key] = [
                sanitize_metadata(item) if isinstance(item, dict) else item for item in value
            ]
        else:
            cleaned[key] = value
    return cleaned


def _valid_ip(candidate: str) -> str | None:
    try:
        return str(ipaddress.ip_address(candidate.strip()))
    except ValueError:
        return None


def get_client_ip(request) -> str | None:
    """Extract and validate client IP so malformed headers cannot trigger DB errors."""
    forwarded = request.META.get("HTTP_X_FORWARDED_FOR", "")
    if forwarded:
        first_ip = _valid_ip(forwarded.split(",")[0])
        if first_ip is not None:
            return first_ip
    remote = request.META.get("REMOTE_ADDR", "")
    return _valid_ip(remote) if remote else None


def record_audit_event(
    *,
    action: str,
    target_model: str,
    target_id: str | int,
    actor=None,
    metadata: dict | None = None,
    ip_address: str | None = None,
) -> AuditLog:
    """Write an immutable AuditLog entry with redacted metadata."""
    actor_role = getattr(actor, "role", "") if actor is not None else ""
    return AuditLog.objects.create(
        actor=actor if actor is not None and getattr(actor, "is_authenticated", False) else None,
        actor_role=actor_role or "",
        action=action,
        target_model=target_model,
        target_id=str(target_id),
        metadata=sanitize_metadata(metadata),
        ip_address=ip_address,
    )
