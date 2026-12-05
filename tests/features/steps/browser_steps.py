from urllib.parse import urljoin, urlparse

from behave import given, when, then

from configs.settings import TEST_APP_URL


@given("the browser window is maximized")
def step_maximize_window(context):
    context.browser.window.maximize()


@when('the user opens the "{path}" page')
def step_open_page_by_path(context, path):
    context.browser.open_url(urljoin(TEST_APP_URL, path))


@then('the current URL path is "{expected_path}"')
def step_verify_url_path(context, expected_path):
    actual_path = urlparse(context.browser.get_current_url()).path
    assert actual_path == expected_path, f"Expected URL path: '{expected_path}', Actual: '{actual_path}'"
