"""Scoped rate-limit throttles for authentication endpoints."""

from rest_framework.throttling import AnonRateThrottle


class LoginRateThrottle(AnonRateThrottle):
    """Throttle login attempts to mitigate credential brute-force attacks."""

    scope = "auth_login"
