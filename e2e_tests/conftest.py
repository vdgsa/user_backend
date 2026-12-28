# https://pytest-django.readthedocs.io/en/stable/database.html#using-an-existing-external-database-for-tests

import os
import pytest

from vdgsa_backend.settings import get_docker_secret

os.environ.setdefault("DJANGO_ALLOW_ASYNC_UNSAFE","true")


# See https://pytest-django.readthedocs.io/en/latest/database.html#using-an-existing-external-database-for-tests
@pytest.fixture(scope='session')
def django_db_setup():
    from django.conf import settings
    # Prevent creation of test database, use the one
    # running in the e2e docker stack instead.
    # This name should match the name used in
    # "dev" mode in the django settings module.
    settings.DATABASES['default'] |= {
        'NAME': 'vdgsa_postgres',
        # This port should match the value of
        # POSTGRES_LOCAL_PORT set in run_pytest.sh
        'PORT': '5434',
        'PASSWORD': get_docker_secret('postgres_password'),
    }
