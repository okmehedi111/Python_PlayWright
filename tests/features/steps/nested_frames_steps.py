from behave import then

from pages.nested_frames import NestedFramesPage


@then('the middle frame contains the text "{expected_text}"')
def step_verify_middle_frame_text(context, expected_text):
    actual_text = context.page_factory.get_loaded_page(NestedFramesPage).get_middle_frame_text()
    assert actual_text == expected_text, f"Expected middle frame text: '{expected_text}', Actual: '{actual_text}'"


@then('the bottom frame contains the text "{expected_text}"')
def step_verify_bottom_frame_text(context, expected_text):
    actual_text = context.page_factory.get_loaded_page(NestedFramesPage).get_bottom_frame_text()
    assert actual_text == expected_text, f"Expected bottom frame text: '{expected_text}', Actual: '{actual_text}'"
