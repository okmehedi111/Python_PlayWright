from urllib.parse import urljoin, urlparse

from behave import given, when, then

from configs.settings import TEST_APP_URL, DEFAULT_SCREENSHOT_DIR


@given("the browser window is maximized")
def step_maximize_window(context):
    context.browser.window.maximize()


@when('the user opens the "{path}" page')
def step_open_page_by_path(context, path):
    context.browser.open_url(urljoin(TEST_APP_URL, path))


@when('the user takes a screenshot named "{screenshot_name}"')
def step_take_screenshot(context, screenshot_name):
    context.screenshot_path = context.browser.take_screenshot(f"{DEFAULT_SCREENSHOT_DIR}/{screenshot_name}")


@then('the current URL path is "{expected_path}"')
def step_verify_url_path(context, expected_path):
    actual_path = urlparse(context.browser.get_current_url()).path
    assert actual_path == expected_path, f"Expected URL path: '{expected_path}', Actual: '{actual_path}'"


@then("the screenshot is saved to a file")
def step_verify_screenshot_saved(context):
    screenshot_path = context.screenshot_path
    assert screenshot_path.is_file() and screenshot_path.stat().st_size > 0, \
        f"Screenshot was not saved: '{screenshot_path}'"
