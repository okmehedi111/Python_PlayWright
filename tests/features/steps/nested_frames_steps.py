from behave import then

from pages.nested_frames import NestedFramesPage


def _get_nested_frames_page(context) -> NestedFramesPage:
    nested_frames_page: NestedFramesPage = context.page_factory.get_page(NestedFramesPage)
    nested_frames_page.wait_for_page_to_load()
    return nested_frames_page


@then('the middle frame contains the text "{expected_text}"')
def step_verify_middle_frame_text(context, expected_text):
    actual_text = _get_nested_frames_page(context).get_middle_frame_text()
    assert actual_text == expected_text, f"Expected middle frame text: '{expected_text}', Actual: '{actual_text}'"


@then('the bottom frame contains the text "{expected_text}"')
def step_verify_bottom_frame_text(context, expected_text):
    actual_text = _get_nested_frames_page(context).get_bottom_frame_text()
    assert actual_text == expected_text, f"Expected bottom frame text: '{expected_text}', Actual: '{actual_text}'"
