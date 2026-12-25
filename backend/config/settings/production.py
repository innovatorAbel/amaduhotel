"""Production settings — hardened for cPanel HTTPS/Passenger deployment."""

from .base import *

DEBUG = False

# Fail closed if critical secrets/configuration are missing
SECRET_KEY = get_env("DJANGO_SECRET_KEY", required=True)
ALLOWED_HOSTS = get_env_list("DJANGO_ALLOWED_HOSTS", "")
if not ALLOWED_HOSTS:
    raise ImproperlyConfigured("DJANGO_ALLOWED_HOSTS must be configured in production.")

DATABASES["default"]["NAME"] = get_env("DATABASE_NAME", required=True)
DATABASES["default"]["USER"] = get_env("DATABASE_USER", required=True)
DATABASES["default"]["PASSWORD"] = get_env("DATABASE_PASSWORD", required=True)
DATABASES["default"]["HOST"] = get_env("DATABASE_HOST", required=True)

# SEC-03: Disallow default predictable /admin/ URL in production
DJANGO_ADMIN_URL = get_env("DJANGO_ADMIN_URL", required=True).lstrip("/")
if not DJANGO_ADMIN_URL.endswith("/"):
    DJANGO_ADMIN_URL += "/"
if DJANGO_ADMIN_URL.lower() == "admin/":
    raise ImproperlyConfigured(
        "DJANGO_ADMIN_URL must be set to a non-default path in production."
    )

# Reverse-proxy HTTPS configuration for Apache/LiteSpeed + Passenger (MAJ-02)
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
USE_X_FORWARDED_HOST = True
SECURE_SSL_REDIRECT = get_env_bool("DJANGO_SECURE_SSL_REDIRECT", default=True)
SESSION_COOKIE_SECURE = get_env_bool("DJANGO_SESSION_COOKIE_SECURE", default=True)
CSRF_COOKIE_SECURE = get_env_bool("DJANGO_CSRF_COOKIE_SECURE", default=True)
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = False  # Enable only after HTTPS stability is confirmed
