from behave import when, then

from pages.javascript_alerts_page import JavascriptAlertsPage


def _page(context) -> JavascriptAlertsPage:
    return context.page_factory.get_page(JavascriptAlertsPage)


@when('the user clicks on the JS Alert button and accepts the dialog')
def step_js_alert_accept(context):
    # Register the handler BEFORE the click, otherwise Playwright auto-dismisses the dialog
    context.browser.dialog.register_dialog_handler(context.browser.dialog.accept)
    _page(context).click_js_alert_button()


@when('the user clicks on the JS Confirm button and dismisses the dialog')
def step_js_confirm_dismiss(context):
    context.browser.dialog.register_dialog_handler(context.browser.dialog.dismiss)
    _page(context).click_js_confirm_button()


@when('the user clicks on the JS Prompt button and enters "{text}"')
def step_js_prompt_enter(context, text):
    context.browser.dialog.register_dialog_handler(
        context.browser.dialog.type_and_accept, prompt_text=text
    )
    _page(context).click_js_prompt_button()


@then('the result message is "{expected}"')
def step_verify_result_message(context, expected):
    actual = _page(context).get_result_text()
    assert actual == expected, f"Expected result message: '{expected}', Actual: '{actual}'"