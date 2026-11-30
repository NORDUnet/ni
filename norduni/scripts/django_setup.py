"""
This module is used to set up Django when running scripts from the command line. It should be imported before importing any models or other Django code.
The nop function can be called to prevent IDEs from complaining about unused imports.
"""
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "norduni.niweb.settings.prod")

from django.conf import settings as django_settings  # noqa: E402

# Override scripts to always use their own file cache so they never share (or create, with restrictive
# permissions) the web app's cache directory.
django_settings.CACHES['default']['LOCATION'] = '/tmp/django_cache_consumer'

django.setup()


def nop():
    pass
