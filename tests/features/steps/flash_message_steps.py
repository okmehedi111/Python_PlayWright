from behave import then

from pages.components.flash_message import FlashMessage


@then('the error message containing "{expected_text}" is displayed')
def step_verify_error_message(context, expected_text):
    actual_text = FlashMessage(context.browser.page).get_error_text()
    assert expected_text in actual_text, \
        f"Expected error message to contain: '{expected_text}', Actual: '{actual_text}'"


@then('the success message containing "{expected_text}" is displayed')
def step_verify_success_message(context, expected_text):
    actual_text = FlashMessage(context.browser.page).get_success_text()
    assert expected_text in actual_text, \
        f"Expected success message to contain: '{expected_text}', Actual: '{actual_text}'"
