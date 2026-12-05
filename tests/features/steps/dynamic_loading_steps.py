from behave import when, then

from pages.dynamic_loading_page import DynamicLoadingPage


@when("the user starts loading")
def step_start_loading(context):
    context.page_factory.get_loaded_page(DynamicLoadingPage).click_start_button()


@then("the loading indicator appears and then disappears")
def step_verify_loading_indicator(context):
    context.page_factory.get_loaded_page(DynamicLoadingPage).wait_for_loading_to_complete()


@then('the dynamically loaded text is "{expected_text}"')
def step_verify_loaded_text(context, expected_text):
    actual_text = context.page_factory.get_loaded_page(DynamicLoadingPage).get_result_text()
    assert actual_text == expected_text, f"Expected loaded text: '{expected_text}', Actual: '{actual_text}'"
