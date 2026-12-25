"""Session authentication subclass returning HTTP 401 + OpenAPI extension."""

from drf_spectacular.extensions import OpenApiAuthenticationExtension
from rest_framework.authentication import SessionAuthentication


class StaffSessionAuthentication(SessionAuthentication):
    """Django SessionAuthentication that returns 401 Unauthorized when unauthenticated.

    Standard DRF SessionAuthentication returns 403 because authenticate_header() returns None.
    Returning 'Session' conforms to API_STANDARDS.md (401 unauthenticated, 403 forbidden).
    """

    def authenticate_header(self, request) -> str:
        return "Session"


class StaffSessionAuthenticationScheme(OpenApiAuthenticationExtension):
    target_class = "config.api.authentication.StaffSessionAuthentication"
    name = "sessionCookieAuth"

    def get_security_definition(self, auto_schema) -> dict:
        return {
            "type": "apiKey",
            "in": "cookie",
            "name": "sessionid",
        }
