# sudo apt-get update && sudo apt-get install -y libatomic1

from .. import shared
from vdgsa_backend.accounts.models import User, MembershipSubscription
import pytest
from playwright.sync_api import Page, expect

from django.conf import settings


@pytest.mark.django_db(transaction=True)
def test_my_user():
    user = shared.make_superuser()
    users = User.objects.all()
    print(settings.DATABASES)
    print('wee', MembershipSubscription.objects.all())
    assert list(users) == [user.user]


@pytest.mark.django_db(transaction=True)
def test_my_user2():
    user = shared.make_superuser()
    users = User.objects.all()
    print(settings.DATABASES)
    print('wee', MembershipSubscription.objects.all())
    assert list(users) == [user.user]


@pytest.mark.django_db(transaction=True)
def test_superuser_login(page: Page):
    user = shared.make_superuser()
    print(User.objects.all())
    print(settings.DATABASES)
    page.goto('http://localhost:1681')
    page.fill('[name=username]', user.username)
    page.fill('[name=password]', user.password)
    page.get_by_role('button').click()

    expect(page.get_by_role('heading').get_by_text('Profile')).to_be_visible()
    page.pause()
