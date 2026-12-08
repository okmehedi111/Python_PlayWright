from behave import when, then
from pages.javascript_alerts_page import JavascriptAlertsPage

@when('the user clicks on the JS Alert button and accepts the dialog')
def step_click_js_alert_and_accept(context):
    alerts_page: JavascriptAlertsPage = context.page_factory.get_page(JavascriptAlertsPage)
    alerts_page.wait_for_page_to_load()
    context.browser.dialog.register_dialog_handler(context.browser.dialog.accept)
    alerts_page.click_js_alert_button()

@when('the user clicks on the JS Confirm button and dismisses the dialog')
def step_click_js_confirm_and_dismiss(context):
    alerts_page: JavascriptAlertsPage = context.page_factory.get_page(JavascriptAlertsPage)
    alerts_page.wait_for_page_to_load()
    context.browser.dialog.register_dialog_handler(context.browser.dialog.dismiss)
    alerts_page.click_js_confirm_button()

@when('the user clicks on the JS Prompt button and enters "{input_text}"')
def step_click_js_prompt_and_enter_text(context, input_text):
    alert_page: JavascriptAlertsPage = context.page_factory.get_page(JavascriptAlertsPage)
    alert_page.wait_for_page_to_load()
    (context.browser.dialog.register_dialog_handler
     (context.browser.dialog.type_and_accept,
            prompt_text= input_text)
     )
    alert_page.click_js_prompt_button()

@then('the result message is "{expected_message}"')
def step_verify_result_message(context, expected_message):
    alerts_page: JavascriptAlertsPage = context.page_factory.get_page(JavascriptAlertsPage)
    actual_message = alerts_page.get_result_text()
    assert actual_message == expected_message, (
        f"Expected result message: '{expected_message}', Actual: '{actual_message}'"
    )



