from behave import when, then

from pages.dropdown_page import DropdownPage


def _get_dropdown_page(context) -> DropdownPage:
    dropdown_page: DropdownPage = context.page_factory.get_page(DropdownPage)
    dropdown_page.wait_for_page_to_load()
    return dropdown_page


@when('the user selects "{option_text}" in the dropdown')
def step_select_option(context, option_text):
    _get_dropdown_page(context).select_option(option_text)


@then('the selected dropdown option is "{expected_text}" with value "{expected_value}"')
def step_verify_selected_option(context, expected_text, expected_value):
    dropdown_page = _get_dropdown_page(context)
    actual_text = dropdown_page.get_selected_text()
    actual_value = dropdown_page.get_selected_value()
    assert actual_text == expected_text, f"Expected selected option: '{expected_text}', Actual: '{actual_text}'"
    assert actual_value == expected_value, f"Expected option value: '{expected_value}', Actual: '{actual_value}'"


@then('the dropdown option "{option_text}" is disabled')
def step_verify_option_disabled(context, option_text):
    assert not _get_dropdown_page(context).is_option_enabled(option_text), \
        f"Option '{option_text}' is expected to be disabled"
