"""Shared transaction & post-commit conventions for domain service layers.

Guidelines:
- Put all DB mutations in domain `services.py`, NEVER in serializers or views.
- Wrap multi-row writes in `transaction.atomic()`.
- Trigger external side effects (SMTP notifications per ADR-008, webhooks, etc.)
  strictly via `transaction.on_commit()` so rolled-back writes never emit side effects.
- Reuse `run_with_deadlock_retry()` from `apps.reservations.services` for InnoDB
  lock-contention operations (MySQL errors 1213 / 1205).
"""

from __future__ import annotations

from collections.abc import Callable

from django.db import transaction


def run_after_commit(callback: Callable[[], None]) -> None:
    """Schedule a side-effect callback to execute only after transaction commit."""
    transaction.on_commit(callback)
