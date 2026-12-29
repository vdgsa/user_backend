# sudo apt-get update && sudo apt-get install -y libatomic1

from django.db import transaction
import subprocess

from django.utils import timezone
from .. import shared
from vdgsa_backend.accounts.models import User, MembershipSubscription
import pytest
from playwright.sync_api import Page, expect

from django.conf import settings


@pytest.mark.django_db(transaction=True)
def test_register_and_purchase_membership(page: Page):
    email = 'batman@vdgsa.org'

    first_name = 'Bat'
    last_name = 'Man'
    address_line_1 = 'Wayne Manor'
    address_line_2 = 'Batcave'
    address_city = 'Gotham'
    address_state = 'IL'
    address_postal_code = '12345AA'
    address_country = 'United States'

    password = 'alsjdfhawluerhalskjhdflkas'

    # Go to the registration page, enter an email
    page.goto(shared.url('/accounts/register/'))

    page.goto(shared.url(""))
    page.get_by_role("link", name="Create an Account").click()
    page.get_by_role("textbox", name="Email").fill(email)
    page.get_by_role("textbox", name="First Name").fill(first_name)
    page.get_by_role("textbox", name="Last Name").fill(last_name)
    page.get_by_role("textbox", name="Address Line 1").fill(address_line_1)
    page.get_by_role("textbox", name="Address Line 2 (Optional)").fill(address_line_2)
    page.get_by_role("textbox", name="City").fill(address_city)
    page.get_by_label("State/Province").select_option(address_state)
    page.get_by_role("textbox", name="ZIP/Postal Code").fill(address_postal_code)
    # United States is the default
    page.get_by_role("button", name="Submit").click()

    expect(page.locator("#almost-done-msg")).to_contain_text("Almost Done!")

    # Get the password set link from an email
    get_email_cmd = f"""
compose_e2e={settings.BASE_DIR.parent}/dev_scripts/compose_e2e

most_recent=$($compose_e2e exec django ls -1 email_logs | tail -n 1)

$compose_e2e exec django cat email_logs/$most_recent
    """
    res = subprocess.run(get_email_cmd, shell=True, capture_output=True, check=True, text=True)
    print(res.stdout)
    password_set_url = res.stdout.split('\n')[-6]

    page.goto(password_set_url)
    page.get_by_role("textbox", name="New password", exact=True).fill(password)
    page.get_by_role("textbox", name="New password confirmation").fill(password)
    page.get_by_role("button", name="Set Password").click()

    page.get_by_role("textbox", name="Email").fill(email)
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Sign In").click()

    # Purchase membership

    # Wait for the form submit handler to be attached.
    # This is a very brittle way to do this, so don't make a habit of it.
    page.wait_for_timeout(1000)
    page.get_by_role("button", name="Checkout").click()
    page.wait_for_url("https://checkout.stripe.com/**")
    page.get_by_role("textbox", name="Card number").click()
    page.get_by_role("textbox", name="Card number").fill("4242 4242 4242 4242")
    page.get_by_role("textbox", name="Card number").press("Tab")
    page.get_by_role("textbox", name="Expiration").fill(f"12 / {timezone.now().year + 1 % 100}")
    page.get_by_role("textbox", name="Credit or debit card CVC/CVV").fill("123")
    page.get_by_role("textbox", name="Credit or debit card CVC/CVV").press("Tab")
    page.get_by_role("textbox", name="Cardholder name").fill("Bat Man")
    page.get_by_role("textbox", name="Cardholder name").press("Tab")
    page.get_by_role("textbox", name="ZIP").fill("12345")
    page.get_by_role("checkbox", name="Save my information with Link").uncheck()
    page.get_by_test_id("hosted-payment-submit-button").click()

    page.wait_for_url(shared.url('**'))
    expect(page.locator("#membership-status-msg")).to_contain_text("Your membership is valid until")
    expect(page.locator("#membership-status-msg")).to_contain_text(f"{timezone.now().year + 1}")

    # Check that fields set during registration stick
    # expect(page.get_by_role("textbox", name="Email")).to_have_value(email)
    expect(page.get_by_role("textbox", name="First Name")).to_have_value(first_name)
    expect(page.get_by_role("textbox", name="Last Name")).to_have_value(last_name)
    expect(page.get_by_role("textbox", name="Address Line 1")).to_have_value(address_line_1)
    expect(page.get_by_role("textbox", name="Address Line 2 (Optional)")).to_have_value(address_line_2)
    expect(page.get_by_role("textbox", name="City")).to_have_value(address_city)
    expect(page.get_by_label("State/Province")).to_have_value(address_state)
    expect(page.get_by_role("textbox", name="ZIP/Postal Code")).to_have_value(address_postal_code)
    expect(page.get_by_label("Country")).to_have_value(address_country)
    expect(page.get_by_role("textbox", name="Phone 1 (Optional)")).to_have_value("")
    expect(page.get_by_role("textbox", name="Phone 2 (Optional)")).to_have_value("")
    expect(page.get_by_role("textbox", name="Website (Optional)")).to_have_value("")


@pytest.mark.django_db(transaction=True)
def test_register_user_from_country_without_states():
    # Register a user from a country that doesn't have states, such as the UK
    pytest.skip('Implement when fixing https://github.com/vdgsa/user_backend/issues/78')
