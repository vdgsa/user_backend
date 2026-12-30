# https://pytest-django.readthedocs.io/en/stable/database.html#using-an-existing-external-database-for-tests

import os

import pytest
from vdgsa_backend.settings import get_docker_secret

os.environ.setdefault("DJANGO_ALLOW_ASYNC_UNSAFE", "true")


# See https://pytest-django.readthedocs.io/en/latest/database.html#using-an-existing-external-database-for-tests
@pytest.fixture(scope="session")
def django_db_setup():
    from django.conf import settings

    print(settings.DATABASES["default"])

    # Prevent creation of test database, use the one
    # running in the e2e docker stack instead.
    settings.DATABASES["default"] |= {
        # We need the password set in the e2e
        "PASSWORD": get_docker_secret("postgres_password"),
    }

    print(settings.DATABASES["default"])
