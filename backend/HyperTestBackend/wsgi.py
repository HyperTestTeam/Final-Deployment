"""
WSGI config for HyperTestBackend project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os

from django.core.management import call_command
from django.core.wsgi import get_wsgi_application
from django.db import connection

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'HyperTestBackend.settings')

application = get_wsgi_application()

if os.environ.get('RENDER'):
    try:
        existing_tables = set(connection.introspection.table_names())
        required_tables = {'contact_contactinquiry', 'careers_careerapplication'}
        if not required_tables.issubset(existing_tables):
            call_command('migrate', interactive=False, verbosity=0)
    except Exception as exc:
        print(f'Auto-migrate warning: {exc}', flush=True)
