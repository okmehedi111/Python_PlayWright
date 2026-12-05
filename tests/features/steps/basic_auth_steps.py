from behave import given, then

from framework.utils.env_provider import EnvProvider
from pages.basic_auth_page import BasicAuthPage


@given('the browser is configured with valid basic auth credentials')
def step_configure_basic_auth(context):
    context.browser.set_basic_authentication(
        EnvProvider.basic_auth_user(),
        EnvProvider.basic_auth_password()
    )


@then("the 'Basic Auth' page is open")
def step_basic_auth_page_is_open(context):
    basic_auth_page: BasicAuthPage = context.page_factory.get_page(BasicAuthPage)
    basic_auth_page.wait_for_page_to_load()
    assert basic_auth_page.is_page_open() is True


@then('the success message is "{expected_message}"')
def step_verify_success_message(context, expected_message):
    basic_auth_page: BasicAuthPage = context.page_factory.get_page(BasicAuthPage)
    actual_message = basic_auth_page.get_success_message()
    assert actual_message == expected_message, (
        f"Expected message: '{expected_message}', Actual: '{actual_message}'"
    )