from behave import when, then

from framework.ui.constants.keyboard import Keys
from pages.key_presses_page import KeyPressesPage


@when("the user focuses the input field")
def step_focus_input_field(context):
    context.page_factory.get_loaded_page(KeyPressesPage).focus_input_field()


@when("the user presses the {key_name} key")
def step_press_key(context, key_name):
    context.browser.press_keys(Keys[key_name].value)


@then('the key press result is "{expected_result}"')
def step_verify_key_press_result(context, expected_result):
    actual_result = context.page_factory.get_loaded_page(KeyPressesPage).get_result_text()
    assert actual_result == expected_result, f"Expected result: '{expected_result}', Actual: '{actual_result}'"
