from behave import when, then

from pages.dynamic_controls_page import DynamicControlsPage


@when("the user removes the checkbox")
def step_remove_checkbox(context):
    context.page_factory.get_loaded_page(DynamicControlsPage).remove_checkbox()


@when("the user enables the input field")
def step_enable_input_field(context):
    context.page_factory.get_loaded_page(DynamicControlsPage).enable_input_field()


@when('the user types "{text}" in the input field')
def step_type_in_input_field(context, text):
    context.page_factory.get_loaded_page(DynamicControlsPage).enter_text(text)


@then("the checkbox is removed")
def step_verify_checkbox_removed(context):
    dynamic_controls_page: DynamicControlsPage = context.page_factory.get_loaded_page(DynamicControlsPage)
    assert not dynamic_controls_page.is_checkbox_displayed(), "Checkbox is still displayed"


@then("the input field is enabled")
def step_verify_input_field_enabled(context):
    dynamic_controls_page: DynamicControlsPage = context.page_factory.get_loaded_page(DynamicControlsPage)
    assert dynamic_controls_page.is_input_field_enabled(), "Input field is not enabled"


@then('the input field value is "{expected_value}"')
def step_verify_input_field_value(context, expected_value):
    actual_value = context.page_factory.get_loaded_page(DynamicControlsPage).get_input_value()
    assert actual_value == expected_value, f"Expected input value: '{expected_value}', Actual: '{actual_value}'"


@then('the message "{expected_message}" is displayed')
def step_verify_message(context, expected_message):
    assert context.page_factory.get_loaded_page(DynamicControlsPage).is_message_displayed(expected_message), \
        f"Message '{expected_message}' is not displayed"
