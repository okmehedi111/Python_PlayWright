from behave import when

from framework.utils.env_provider import EnvProvider
from pages.login_page import LoginPage


def _get_login_page(context) -> LoginPage:
    login_page: LoginPage = context.page_factory.get_page(LoginPage)
    login_page.wait_for_page_to_load()
    return login_page


@when('the user logs in with the invalid password "{password}"')
def step_login_with_invalid_password(context, password):
    _get_login_page(context).login(EnvProvider.test_user(), password)


@when("the user clears the login fields")
def step_clear_login_fields(context):
    _get_login_page(context).clear_fields()


@when("the user logs in with valid credentials")
def step_login_with_valid_credentials(context):
    _get_login_page(context).login(EnvProvider.test_user(), EnvProvider.test_password())
