from behave import when, then
from pages.javascript_alerts_page import JavascriptAlertsPage

@when('the user clicks the JS Alert button')
def step_click_js_alert(context):
    alerts_page: JavascriptAlertsPage = context.page_factory.get_page(JavascriptAlertsPage)
    alerts_page.wait_for_page_to_load()
    alerts_page.click_js_alert_button()


@then('the result message is "{expected_message}"')
def step_verify_result_message(context, expected_message):
    alerts_page: JavascriptAlertsPage = context.page_factory.get_page(JavascriptAlertsPage)
    assert alerts_page.get_result_text() == expected_message