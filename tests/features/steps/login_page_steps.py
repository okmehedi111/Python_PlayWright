from behave import when

from framework.utils.env_provider import EnvProvider
from pages.login_page import LoginPage


@when('the user logs in with the invalid password "{password}"')
def step_login_with_invalid_password(context, password):
    context.page_factory.get_loaded_page(LoginPage).login(EnvProvider.test_user(), password)


@when("the user clears the login fields")
def step_clear_login_fields(context):
    context.page_factory.get_loaded_page(LoginPage).clear_fields()


@when("the user logs in with valid credentials")
def step_login_with_valid_credentials(context):
    context.page_factory.get_loaded_page(LoginPage).login(EnvProvider.test_user(), EnvProvider.test_password())
