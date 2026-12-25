"""Shared serializer validation utilities for Amadu Hotel APIs."""

from __future__ import annotations

import re
from datetime import date
from decimal import Decimal

from rest_framework import serializers

from apps.guests.utils import normalize_phone_number

_ISO_CURRENCY_RE = re.compile(r"^[A-Z]{3}$")


def validate_half_open_date_range(
    check_in_date: date,
    check_out_date: date,
    *,
    min_check_in: date | None = None,
    max_stay_nights: int | None = None,
) -> tuple[date, date]:
    """Validate [check_in_date, check_out_date) stay intervals consistently."""
    if check_out_date <= check_in_date:
        raise serializers.ValidationError(
            {"check_out_date": ["Check-out date must be after check-in date."]}
        )
    if min_check_in is not None and check_in_date < min_check_in:
        raise serializers.ValidationError(
            {"check_in_date": ["Check-in date cannot be in the past."]}
        )
    if max_stay_nights is not None and (check_out_date - check_in_date).days > max_stay_nights:
        raise serializers.ValidationError(
            {"check_out_date": [f"Stay cannot exceed {max_stay_nights} nights."]}
        )
    return check_in_date, check_out_date


def validate_currency_code(value: str) -> str:
    """Validate uppercase 3-letter ISO 4217 currency code."""
    normalized = value.strip().upper()
    if not _ISO_CURRENCY_RE.match(normalized):
        raise serializers.ValidationError("Currency must be a valid 3-letter ISO 4217 code.")
    return normalized


def validate_non_negative_decimal(value: Decimal) -> Decimal:
    """Ensure monetary decimal values are non-negative."""
    if value < Decimal("0.00"):
        raise serializers.ValidationError("Amount cannot be negative.")
    return value


def validate_phone_number(value: str) -> str:
    """Validate and normalize international/local phone numbers."""
    normalized = normalize_phone_number(value)
    digits = normalized.lstrip("+")
    if not digits.isdigit() or not (7 <= len(digits) <= 15):
        raise serializers.ValidationError("Enter a valid phone number (7 to 15 digits).")
    return normalized


def validate_trimmed_non_empty(value: str, field_label: str = "Value") -> str:
    """Reject blank/whitespace-only strings."""
    cleaned = value.strip()
    if not cleaned:
        raise serializers.ValidationError(f"{field_label} cannot be blank.")
    return cleaned
