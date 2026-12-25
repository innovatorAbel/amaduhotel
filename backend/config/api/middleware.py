"""Session inactivity + absolute lifetime enforcement & private no-store cache headers."""

import time

from django.conf import settings
from django.contrib.auth import logout

_SESSION_LAST_ACTIVITY_KEY = "_amadu_last_activity_ts"
_SESSION_CREATED_AT_KEY = "_amadu_session_created_ts"
_PRIVATE_API_PREFIXES = ("/api/v1/auth/", "/api/v1/reception/", "/api/v1/admin/")


def initialize_staff_session(request) -> None:
    """Stamp creation and initial activity timestamps upon login."""
    now = int(time.time())
    request.session[_SESSION_CREATED_AT_KEY] = now
    request.session[_SESSION_LAST_ACTIVITY_KEY] = now


class StaffSessionTimeoutMiddleware:
    """Enforce both inactivity timeout (SEC-02: 8h) and absolute max lifetime (12h).

    Prevents indefinitely extending sessions while cleanly invalidating expired sessions
    server-side before DRF views execute (so API returns 401).
    """

    def __init__(self, get_response) -> None:
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            now = int(time.time())
            inactivity_limit = getattr(settings, "SESSION_INACTIVITY_TIMEOUT_SECONDS", 28800)
            absolute_limit = getattr(settings, "SESSION_ABSOLUTE_TIMEOUT_SECONDS", 43200)

            created_at = request.session.get(_SESSION_CREATED_AT_KEY)
            last_activity = request.session.get(_SESSION_LAST_ACTIVITY_KEY)

            if created_at is None or last_activity is None:
                # Session existed without timestamps (e.g., Django test force_login); stamp now.
                initialize_staff_session(request)
            elif (now - int(last_activity)) > inactivity_limit or (
                now - int(created_at)
            ) > absolute_limit:
                logout(request)
            else:
                # Update last activity timestamp only when authenticated & within limits.
                request.session[_SESSION_LAST_ACTIVITY_KEY] = now

        response = self.get_response(request)

        if request.path.startswith(_PRIVATE_API_PREFIXES):
            response["Cache-Control"] = "no-store, private"

        return response
