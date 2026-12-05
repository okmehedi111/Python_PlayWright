import uuid

from behave import when, then

from pages.dynamic_controls_page import DynamicControlsPage


@then("the 'Dynamic Controls' page is open")
def step_dynamic_controls_page_is_open(context):
    dynamic_controls_page: DynamicControlsPage = context.page_factory.get_page(DynamicControlsPage)
    dynamic_controls_page.wait_for_page_to_load()
    assert dynamic_controls_page.is_page_open() is True


@when('the user enables the input field')
def step_enable_input_field(context):
    dynamic_controls_page: DynamicControlsPage = context.page_factory.get_page(DynamicControlsPage)
    dynamic_controls_page.click_enable_button()
    dynamic_controls_page.wait_for_enable_message()
    dynamic_controls_page.wait_for_input_enabled()


@when('the user enters a random text in the input field')
def step_enter_random_text(context):
    dynamic_controls_page: DynamicControlsPage = context.page_factory.get_page(DynamicControlsPage)
    context.entered_text = str(uuid.uuid4())
    dynamic_controls_page.enter_text(context.entered_text)


@then('the input field contains the entered text')
def step_verify_input_value(context):
    dynamic_controls_page: DynamicControlsPage = context.page_factory.get_page(DynamicControlsPage)
    actual_value = dynamic_controls_page.get_input_value()
    assert actual_value == context.entered_text, (
        f"Expected input value: {context.entered_text}, Actual input value: {actual_value}"
    )