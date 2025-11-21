"""Minimal Django settings for tests."""

import secrets

SECRET_KEY = secrets.token_urlsafe(32)  # nosec B105

INSTALLED_APPS = [
    "document_generator",
]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
    }
}

USE_TZ = True

