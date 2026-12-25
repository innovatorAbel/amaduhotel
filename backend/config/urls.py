"""Root URL configuration for Amadu Hotel Digital Platform (/api/v1/)."""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework.permissions import AllowAny

from apps.accounts.models import User
from config.api.permissions import IsAdminRole
from config.views import health_check, liveness_check

_SCHEMA_PERMISSIONS = [AllowAny] if settings.DEBUG else [IsAdminRole]


def _admin_has_permission(request) -> bool:
    """SEC-03: Restrict Django Admin strictly to active ADMIN or superuser accounts."""
    user = request.user
    return bool(
        user.is_authenticated
        and user.is_active
        and (user.is_superuser or getattr(user, "role", "") == User.Role.ADMIN)
    )


admin.site.has_permission = _admin_has_permission

urlpatterns = [
    path(settings.DJANGO_ADMIN_URL, admin.site.urls),
    path("api/v1/health/live/", liveness_check, name="api-v1-health-live"),
    path("api/v1/health/", health_check, name="api-v1-health"),
    path(
        "api/v1/schema/",
        SpectacularAPIView.as_view(permission_classes=_SCHEMA_PERMISSIONS),
        name="api-v1-schema",
    ),
    path(
        "api/v1/docs/",
        SpectacularSwaggerView.as_view(
            url_name="api-v1-schema",
            permission_classes=_SCHEMA_PERMISSIONS,
        ),
        name="api-v1-docs",
    ),
    path("api/v1/auth/", include("apps.accounts.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
