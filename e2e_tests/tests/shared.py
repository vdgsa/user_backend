from dataclasses import dataclass
from urllib.parse import urljoin

from vdgsa_backend.accounts.models import User


@dataclass
class TestUser:
    user: User
    username: str
    password: str


def make_superuser(username: str = "superuser@vdgsa.org") -> TestUser:
    password = "askdjhfalsjkdhfalsjhdfalsjdhf"
    user = User.objects.create_superuser(username, username, password)
    return TestUser(user, username=username, password=password)


def make_user(username: str) -> TestUser:
    password = "askdjhfalsjkdhfalsjhdfalsjdhf"
    user = User.objects.create_user(username, username, password)
    return TestUser(user, username=username, password=password)


def url(path: str) -> str:
    # This port must match the value of NGINX_PORT set in dev_scripts/compose_e2e
    return urljoin("http://localhost:1681", path)
