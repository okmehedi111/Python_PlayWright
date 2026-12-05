from behave import when, then

from pages.javascript_alerts_page import JavascriptAlertsPage


def _get_alerts_page(context) -> JavascriptAlertsPage:
    alerts_page: JavascriptAlertsPage = context.page_factory.get_page(JavascriptAlertsPage)
    alerts_page.wait_for_page_to_load()
    return alerts_page


@when("the user clicks the JS Alert button and accepts the dialog")
def step_click_js_alert_and_accept(context):
    alerts_page = _get_alerts_page(context)
    context.browser.dialog.register_dialog_handler(context.browser.dialog.accept)
    alerts_page.click_js_alert_button()


@when("the user clicks the JS Confirm button and dismisses the dialog")
def step_click_js_confirm_and_dismiss(context):
    alerts_page = _get_alerts_page(context)
    context.browser.dialog.register_dialog_handler(context.browser.dialog.dismiss)
    alerts_page.click_js_confirm_button()


@when('the user clicks the JS Prompt button and enters "{input_text}"')
def step_click_js_prompt_and_enter_text(context, input_text):
    alerts_page = _get_alerts_page(context)
    context.browser.dialog.register_dialog_handler(context.browser.dialog.type_and_accept, prompt_text=input_text)
    alerts_page.click_js_prompt_button()


@then('the dialog message is "{expected_message}"')
def step_verify_dialog_message(context, expected_message):
    actual_message = context.browser.dialog.last_message
    assert actual_message == expected_message, f"Expected dialog message: '{expected_message}', Actual: '{actual_message}'"


@then('the result message is "{expected_message}"')
def step_verify_result_message(context, expected_message):
    actual_message = _get_alerts_page(context).get_result_text()
    assert actual_message == expected_message, f"Expected result: '{expected_message}', Actual: '{actual_message}'"
