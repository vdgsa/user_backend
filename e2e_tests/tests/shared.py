from dataclasses import dataclass

from vdgsa_backend.accounts.models import User


@dataclass
class TestUser:
    user: User
    username: str
    password: str


def make_superuser(username: str = 'superuser@vdgsa.org') -> TestUser:
    password = 'askdjhfalsjkdhfalsjhdfalsjdhf'
    user = User.objects.create_superuser(username, username, password)
    return TestUser(user, username=username, password=password)


def make_user(username: str) -> TestUser:
    password = 'askdjhfalsjkdhfalsjhdfalsjdhf'
    user = User.objects.create_user(username, username, password)
    return TestUser(user, username=username, password=password)
