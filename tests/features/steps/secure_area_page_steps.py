from behave import when, then
from pages.secure_area_page import SecureAreaPage

@then('the login success message is displayed')
def step_verify_login_success_message(context):
    secure_area_page: SecureAreaPage = context.page_factory.get_page(SecureAreaPage)
    secure_area_page.wait_for_page_to_load()
    assert secure_area_page.is_page_open() is True
    
    expected_message = context.test_config.get("login_success_message")
    actual_message = secure_area_page.get_message_text()
    assert actual_message == expected_message, (
        f"Expected message: '{expected_message}', Actual: '{actual_message}'"
    )

@when('the user logs out')
def step_logout(context):
    secure_area_page: SecureAreaPage = context.page_factory.get_page(SecureAreaPage)
    secure_area_page.click_logout_button()
