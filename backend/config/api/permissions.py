"""Fail-closed role-based DRF permission classes (SEC-01 & M3.2)."""

from rest_framework.permissions import BasePermission

from apps.accounts.models import User

ALLOWED_STAFF_ROLES = {User.Role.ADMIN, User.Role.RECEPTIONIST}


def _is_active_user(user) -> bool:
    return bool(user and user.is_authenticated and user.is_active)


class IsActiveStaff(BasePermission):
    """Allow only active authenticated staff with an assigned V1 role (or superuser)."""

    message = "Active staff authentication is required."

    def has_permission(self, request, view) -> bool:
        user = request.user
        return _is_active_user(user) and (user.is_superuser or user.role in ALLOWED_STAFF_ROLES)


class IsAdminRole(BasePermission):
    """Allow only active ADMIN role (or superuser). Never relies on is_staff alone."""

    message = "Administrator privileges are required."

    def has_permission(self, request, view) -> bool:
        user = request.user
        return _is_active_user(user) and (user.is_superuser or user.role == User.Role.ADMIN)


class IsReceptionistOrAdmin(BasePermission):
    """Allow active RECEPTIONIST or ADMIN staff (fail closed on blank role)."""

    message = "Reception or Administrator privileges are required."

    def has_permission(self, request, view) -> bool:
        user = request.user
        return _is_active_user(user) and (user.is_superuser or user.role in ALLOWED_STAFF_ROLES)


class CanAccessFullGuestDocuments(BasePermission):
    """SEC-01: Full unmasked guest document numbers are restricted to active ADMIN only."""

    message = "Full guest document access requires Administrator privileges."

    def has_permission(self, request, view) -> bool:
        user = request.user
        return _is_active_user(user) and (user.is_superuser or user.role == User.Role.ADMIN)
