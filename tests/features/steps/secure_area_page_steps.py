from behave import when, then

from pages.secure_area_page import SecureAreaPage


def _get_secure_area_page(context) -> SecureAreaPage:
    secure_area_page: SecureAreaPage = context.page_factory.get_page(SecureAreaPage)
    secure_area_page.wait_for_page_to_load()
    return secure_area_page


@then("the logout button is visible")
def step_verify_logout_button(context):
    assert _get_secure_area_page(context).is_logout_button_displayed() is True, "Logout button is not displayed"


@when("the user logs out")
def step_logout(context):
    _get_secure_area_page(context).click_logout_button()
