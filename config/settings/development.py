"""Local development — SQLite, verbose errors, console email."""
from .base import *  # noqa: F401,F403

DEBUG = True

ALLOWED_HOSTS = ["localhost", "127.0.0.1", "0.0.0.0"]

# Serve media locally via Django's static helper (see config/urls.py)
MEDIA_URL = "/media/"

# Friendly console email for contact form testing
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# Loosen password rules just for dev speed (never ship this)
AUTH_PASSWORD_VALIDATORS = []

INTERNAL_IPS = ["127.0.0.1"]

# Django Debug Toolbar (optional — add to requirements if you want it)
# if "debug_toolbar" in INSTALLED_APPS:
#     MIDDLEWARE.insert(0, "debug_toolbar.middleware.DebugToolbarMiddleware")