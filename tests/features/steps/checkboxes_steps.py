from behave import when, then

from framework.ui.constants.elements import CheckboxState
from pages.checkboxes_page import CheckboxesPage


@when("the user clicks all checkboxes")
def step_click_all_checkboxes(context):
    context.page_factory.get_loaded_page(CheckboxesPage).click_all_checkboxes()


@then("checkbox {number:d} is {state}")
def step_verify_checkbox_state(context, number, state):
    expected_checked = state == CheckboxState.CHECKED.value
    actual_checked = context.page_factory.get_loaded_page(CheckboxesPage).is_checkbox_checked(number)
    assert actual_checked == expected_checked, f"Expected checkbox {number} to be {state}, but it is not"
