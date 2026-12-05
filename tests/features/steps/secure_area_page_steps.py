from behave import when, then

from pages.secure_area_page import SecureAreaPage


@then("the logout button is visible")
def step_verify_logout_button(context):
    secure_area_page: SecureAreaPage = context.page_factory.get_loaded_page(SecureAreaPage)
    assert secure_area_page.is_logout_button_displayed() is True, "Logout button is not displayed"


@when("the user logs out")
def step_logout(context):
    context.page_factory.get_loaded_page(SecureAreaPage).click_logout_button()
