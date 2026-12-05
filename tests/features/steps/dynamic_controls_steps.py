from behave import when, then

from pages.dynamic_controls_page import DynamicControlsPage


def _get_dynamic_controls_page(context) -> DynamicControlsPage:
    dynamic_controls_page: DynamicControlsPage = context.page_factory.get_page(DynamicControlsPage)
    dynamic_controls_page.wait_for_page_to_load()
    return dynamic_controls_page


@when("the user removes the checkbox")
def step_remove_checkbox(context):
    _get_dynamic_controls_page(context).remove_checkbox()


@when("the user enables the input field")
def step_enable_input_field(context):
    _get_dynamic_controls_page(context).enable_input_field()


@when('the user types "{text}" in the input field')
def step_type_in_input_field(context, text):
    _get_dynamic_controls_page(context).enter_text(text)


@then("the checkbox is removed")
def step_verify_checkbox_removed(context):
    assert not _get_dynamic_controls_page(context).is_checkbox_displayed(), "Checkbox is still displayed"


@then("the input field is enabled")
def step_verify_input_field_enabled(context):
    assert _get_dynamic_controls_page(context).is_input_field_enabled(), "Input field is not enabled"


@then('the input field value is "{expected_value}"')
def step_verify_input_field_value(context, expected_value):
    actual_value = _get_dynamic_controls_page(context).get_input_value()
    assert actual_value == expected_value, f"Expected input value: '{expected_value}', Actual: '{actual_value}'"


@then('the message "{expected_message}" is displayed')
def step_verify_message(context, expected_message):
    assert _get_dynamic_controls_page(context).is_message_displayed(expected_message), \
        f"Message '{expected_message}' is not displayed"
