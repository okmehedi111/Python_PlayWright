from behave import when, then

from pages.dynamic_loading_page import DynamicLoadingPage


def _get_dynamic_loading_page(context) -> DynamicLoadingPage:
    dynamic_loading_page: DynamicLoadingPage = context.page_factory.get_page(DynamicLoadingPage)
    dynamic_loading_page.wait_for_page_to_load()
    return dynamic_loading_page


@when("the user starts loading")
def step_start_loading(context):
    _get_dynamic_loading_page(context).click_start_button()


@then("the loading indicator appears and then disappears")
def step_verify_loading_indicator(context):
    _get_dynamic_loading_page(context).wait_for_loading_to_complete()


@then('the dynamically loaded text is "{expected_text}"')
def step_verify_loaded_text(context, expected_text):
    actual_text = _get_dynamic_loading_page(context).get_result_text()
    assert actual_text == expected_text, f"Expected loaded text: '{expected_text}', Actual: '{actual_text}'"
