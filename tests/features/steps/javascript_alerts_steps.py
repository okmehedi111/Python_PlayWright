from behave import when, then

from pages.javascript_alerts_page import JavascriptAlertsPage


@when("the user clicks the JS Alert button and accepts the dialog")
def step_click_js_alert_and_accept(context):
    alerts_page = context.page_factory.get_loaded_page(JavascriptAlertsPage)
    context.browser.dialog.register_dialog_handler(context.browser.dialog.accept)
    alerts_page.click_js_alert_button()


@when("the user clicks the JS Confirm button and dismisses the dialog")
def step_click_js_confirm_and_dismiss(context):
    alerts_page = context.page_factory.get_loaded_page(JavascriptAlertsPage)
    context.browser.dialog.register_dialog_handler(context.browser.dialog.dismiss)
    alerts_page.click_js_confirm_button()


@when('the user clicks the JS Prompt button and enters "{input_text}"')
def step_click_js_prompt_and_enter_text(context, input_text):
    alerts_page = context.page_factory.get_loaded_page(JavascriptAlertsPage)
    context.browser.dialog.register_dialog_handler(context.browser.dialog.type_and_accept, prompt_text=input_text)
    alerts_page.click_js_prompt_button()


@then('the dialog message is "{expected_message}"')
def step_verify_dialog_message(context, expected_message):
    actual_message = context.browser.dialog.last_message
    assert actual_message == expected_message, \
        f"Expected dialog message: '{expected_message}', Actual: '{actual_message}'"


@then('the result message is "{expected_message}"')
def step_verify_result_message(context, expected_message):
    actual_message = context.page_factory.get_loaded_page(JavascriptAlertsPage).get_result_text()
    assert actual_message == expected_message, f"Expected result: '{expected_message}', Actual: '{actual_message}'"
