"""URL routes for /api/v1/auth/."""

from django.urls import path

from apps.accounts.views import (
    CsrfTokenView,
    CurrentStaffView,
    StaffLoginView,
    StaffLogoutView,
)

urlpatterns = [
    path("csrf/", CsrfTokenView.as_view(), name="auth-csrf"),
    path("login/", StaffLoginView.as_view(), name="auth-login"),
    path("logout/", StaffLogoutView.as_view(), name="auth-logout"),
    path("me/", CurrentStaffView.as_view(), name="auth-me"),
]
