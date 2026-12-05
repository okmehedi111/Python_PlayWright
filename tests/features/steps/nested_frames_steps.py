from behave import then

from pages.nested_frames import NestedFramesPage


@then("the 'Nested Frames' page is open")
def step_nested_frames_page_is_open(context):
    nested_frames_page: NestedFramesPage = context.page_factory.get_page(NestedFramesPage)
    nested_frames_page.wait_for_page_to_load()
    assert nested_frames_page.is_page_open() is True


@then('the left frame contains the text "{expected_text}"')
def step_verify_left_frame_text(context, expected_text):
    nested_frames_page: NestedFramesPage = context.page_factory.get_page(NestedFramesPage)
    actual_text = nested_frames_page.get_left_frame_text()
    assert actual_text == expected_text, (
        f"Expected left frame text: '{expected_text}', Actual: '{actual_text}'"
    )


@then('the right frame contains the text "{expected_text}"')
def step_verify_right_frame_text(context, expected_text):
    nested_frames_page: NestedFramesPage = context.page_factory.get_page(NestedFramesPage)
    actual_text = nested_frames_page.get_right_frame_text()
    assert actual_text == expected_text, (
        f"Expected right frame text: '{expected_text}', Actual: '{actual_text}'"
    )