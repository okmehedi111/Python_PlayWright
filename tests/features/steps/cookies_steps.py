from behave import when, then

from configs.settings import TEST_APP_URL


@when('the user adds a cookie "{name}" with the value "{value}"')
def step_add_cookie(context, name, value):
    context.browser.add_cookie(name, value, TEST_APP_URL)


@then('the cookie "{name}" has the value "{expected_value}"')
def step_verify_cookie_value(context, name, expected_value):
    cookie = context.browser.get_cookie(name)
    assert cookie is not None, f"Cookie '{name}' was not found"
    assert cookie["value"] == expected_value, (
        f"Expected cookie value: '{expected_value}', Actual: '{cookie['value']}'"
    )


@when('the user clears all cookies')
def step_clear_cookies(context):
    context.browser.clear_cookies()


@then('the cookie "{name}" does not exist')
def step_verify_cookie_removed(context, name):
    assert context.browser.get_cookie(name) is None, f"Cookie '{name}' still exists"