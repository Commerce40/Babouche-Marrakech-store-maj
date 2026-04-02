"""Settings package for core.

By default, use development settings. Override by setting DJANGO_SETTINGS_MODULE
to `core.settings.prod` in production.
"""

from .dev import *  # default to dev for local development
