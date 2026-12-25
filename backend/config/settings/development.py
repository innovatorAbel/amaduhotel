"""Local development settings."""

from .base import *

DEBUG = get_env_bool("DJANGO_DEBUG", default=True)

if not SECRET_KEY:
    # Development-only fallback when DJANGO_SECRET_KEY is unset locally
    SECRET_KEY = "django-insecure-dev-only-change-before-staging-or-production"  # noqa: S105

if not CSRF_TRUSTED_ORIGINS:
    CSRF_TRUSTED_ORIGINS = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]

# Enable DRF browsable API during local development only
REST_FRAMEWORK["DEFAULT_RENDERER_CLASSES"] = [
    "rest_framework.renderers.JSONRenderer",
    "rest_framework.renderers.BrowsableAPIRenderer",
]
