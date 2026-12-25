"""Staff authentication endpoints (ADR-005, SEC-02): CSRF, login, logout, me."""

from django.contrib.auth import authenticate, login, logout
from django.middleware.csrf import get_token
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect, ensure_csrf_cookie
from drf_spectacular.utils import OpenApiResponse, extend_schema
from rest_framework import serializers, status
from rest_framework.exceptions import AuthenticationFailed
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.accounts.models import User
from apps.accounts.serializers import CurrentStaffSerializer, LoginSerializer
from apps.audit.services import get_client_ip, record_audit_event
from config.api.middleware import initialize_staff_session
from config.api.permissions import ALLOWED_STAFF_ROLES, IsActiveStaff
from config.api.throttles import LoginRateThrottle

_GENERIC_LOGIN_ERROR = "Invalid credentials."


def _lookup_username(identifier: str) -> str:
    """Resolve email to username if needed without revealing existence externally."""
    if "@" in identifier:
        matched = User.objects.filter(email__iexact=identifier).values_list("username", flat=True)
        return matched.first() or identifier
    return identifier


class CsrfResponseSerializer(serializers.Serializer):
    csrf_token = serializers.CharField()


@method_decorator(ensure_csrf_cookie, name="dispatch")
class CsrfTokenView(APIView):
    """Bootstrap CSRF cookie and return token for same-origin SPA."""

    permission_classes = [AllowAny]

    @extend_schema(responses={200: CsrfResponseSerializer}, tags=["Auth"])
    def get(self, request: Request) -> Response:
        response = Response({"csrf_token": get_token(request)}, status=status.HTTP_200_OK)
        response["Cache-Control"] = "no-store, private"
        return response


@method_decorator(csrf_protect, name="dispatch")
class StaffLoginView(APIView):
    """Authenticate active staff via Django session cookie (CSRF-protected & throttled)."""

    permission_classes = [AllowAny]
    throttle_classes = [LoginRateThrottle]

    @extend_schema(
        request=LoginSerializer,
        responses={200: CurrentStaffSerializer, 401: OpenApiResponse(description="Invalid creds")},
        tags=["Auth"],
    )
    def post(self, request: Request) -> Response:
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        identifier = serializer.validated_data["identifier"]
        password = serializer.validated_data["password"]
        username = _lookup_username(identifier)

        user = authenticate(request, username=username, password=password)
        if user is None or not user.is_active:
            record_audit_event(
                action="AUTH_LOGIN_FAILED",
                target_model="accounts.User",
                target_id="unknown",
                metadata={"reason": "invalid_or_inactive"},
                ip_address=get_client_ip(request),
            )
            raise AuthenticationFailed(_GENERIC_LOGIN_ERROR)

        if not (user.is_superuser or user.role in ALLOWED_STAFF_ROLES):
            record_audit_event(
                action="AUTH_LOGIN_DENIED_ROLE",
                target_model="accounts.User",
                target_id=user.pk,
                metadata={"reason": "missing_valid_role"},
                ip_address=get_client_ip(request),
            )
            raise AuthenticationFailed(_GENERIC_LOGIN_ERROR)

        # login() rotates the session key to prevent session fixation.
        login(request, user)
        initialize_staff_session(request)

        record_audit_event(
            action="AUTH_LOGIN_SUCCESS",
            target_model="accounts.User",
            target_id=user.pk,
            actor=user,
            ip_address=get_client_ip(request),
        )
        return Response(CurrentStaffSerializer(user).data, status=status.HTTP_200_OK)


@method_decorator(csrf_protect, name="dispatch")
class StaffLogoutView(APIView):
    """Flush server-side session and log out authenticated staff."""

    permission_classes = [IsActiveStaff]

    @extend_schema(request=None, responses={204: None}, tags=["Auth"])
    def post(self, request: Request) -> Response:
        record_audit_event(
            action="AUTH_LOGOUT",
            target_model="accounts.User",
            target_id=request.user.pk,
            actor=request.user,
            ip_address=get_client_ip(request),
        )
        logout(request)
        return Response(status=status.HTTP_204_NO_CONTENT)


class CurrentStaffView(APIView):
    """Return the currently authenticated staff profile and role."""

    permission_classes = [IsActiveStaff]

    @extend_schema(responses={200: CurrentStaffSerializer}, tags=["Auth"])
    def get(self, request: Request) -> Response:
        return Response(CurrentStaffSerializer(request.user).data, status=status.HTTP_200_OK)
