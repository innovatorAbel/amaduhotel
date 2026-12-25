"""Phone number normalization utility for guest lookup."""

import re

_NON_PHONE_CHARS = re.compile(r"[^\d+]")


def normalize_phone_number(raw: str) -> str:
    """Normalize international or local phone numbers consistently.

    Strips whitespace and punctuation, converts leading '00' to '+', and preserves
    a single leading '+' when provided. Does NOT assume uniqueness (shared family phones).
    """
    cleaned = _NON_PHONE_CHARS.sub("", raw.strip())
    if cleaned.startswith("00"):
        cleaned = "+" + cleaned[2:]
    if "+" in cleaned[1:]:
        cleaned = cleaned[0] + cleaned[1:].replace("+", "")
    return cleaned
