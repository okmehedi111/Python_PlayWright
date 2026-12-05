from behave import when, then

from framework.ui.constants.elements import CheckboxState
from pages.checkboxes_page import CheckboxesPage


def _get_checkboxes_page(context) -> CheckboxesPage:
    checkboxes_page: CheckboxesPage = context.page_factory.get_page(CheckboxesPage)
    checkboxes_page.wait_for_page_to_load()
    return checkboxes_page


@when("the user clicks all checkboxes")
def step_click_all_checkboxes(context):
    _get_checkboxes_page(context).click_all_checkboxes()


@then("checkbox {number:d} is {state}")
def step_verify_checkbox_state(context, number, state):
    expected_checked = state == CheckboxState.CHECKED.value
    actual_checked = _get_checkboxes_page(context).is_checkbox_checked(number)
    assert actual_checked == expected_checked, f"Expected checkbox {number} to be {state}, but it is not"
