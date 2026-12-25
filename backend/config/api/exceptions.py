"""Consistent API error-response envelope handler with request ID propagation."""

import logging

from rest_framework import status
from rest_framework.exceptions import (
    APIException,
    AuthenticationFailed,
    NotAuthenticated,
    PermissionDenied,
    Throttled,
    ValidationError,
)
from rest_framework.response import Response
from rest_framework.views import exception_handler as drf_exception_handler

from config.api.observability import generate_request_id, get_current_request_id

logger = logging.getLogger("amadu.api")


class ConflictAPIException(APIException):
    """HTTP 409 Conflict exception carrying a domain error code."""

    status_code = status.HTTP_409_CONFLICT
    default_detail = "The request conflicts with the current state of the resource."
    default_code = "CONFLICT"

    def __init__(self, detail: str | None = None, code: str | None = None) -> None:
        self.error_code = code or self.default_code
        super().__init__(detail=detail or self.default_detail, code=self.error_code)


def _code_for_exception(exc: Exception, http_status: int) -> str:
    if isinstance(exc, ConflictAPIException):
        return exc.error_code
    if isinstance(exc, ValidationError):
        return "VALIDATION_ERROR"
    if isinstance(exc, (NotAuthenticated, AuthenticationFailed)):
        return "UNAUTHENTICATED"
    if isinstance(exc, PermissionDenied):
        return "PERMISSION_DENIED"
    if isinstance(exc, Throttled):
        return "RATE_LIMITED"
    if http_status == status.HTTP_404_NOT_FOUND:
        return "NOT_FOUND"
    if http_status == status.HTTP_409_CONFLICT:
        return "CONFLICT"
    if http_status == status.HTTP_405_METHOD_NOT_ALLOWED:
        return "METHOD_NOT_ALLOWED"
    if http_status >= status.HTTP_500_INTERNAL_SERVER_ERROR:
        return "INTERNAL_ERROR"
    return "API_ERROR"


def _resolve_request_id(context: dict) -> str:
    request = context.get("request")
    if request is not None:
        rid = getattr(request, "request_id", None)
        if rid:
            return rid
    return get_current_request_id() or generate_request_id()


def api_exception_handler(exc: Exception, context: dict) -> Response:
    """Wrap ALL DRF and unexpected server errors in the standard {error: {...}} envelope."""
    request_id = _resolve_request_id(context)
    response = drf_exception_handler(exc, context)

    if response is None:
        # Unexpected unhandled exception: log safely server-side, never leak internals to client.
        logger.exception("Unhandled API exception", extra={"request_id": request_id})
        return Response(
            {
                "error": {
                    "code": "INTERNAL_ERROR",
                    "message": "An unexpected internal error occurred.",
                    "details": {},
                    "request_id": request_id,
                }
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            headers={"X-Request-ID": request_id},
        )

    code = _code_for_exception(exc, response.status_code)
    data = response.data

    if isinstance(data, dict) and "detail" in data and len(data) == 1:
        message = str(data["detail"])
        details: dict | list = {}
    elif isinstance(data, dict):
        message = "Request validation failed." if response.status_code == 400 else "Request failed."
        details = data
    elif isinstance(data, list):
        message = str(data[0]) if data else "Request failed."
        details = data
    else:
        message = str(data)
        details = {}

    response.data = {
        "error": {
            "code": code,
            "message": message,
            "details": details,
            "request_id": request_id,
        }
    }
    response["X-Request-ID"] = request_id
    return response
