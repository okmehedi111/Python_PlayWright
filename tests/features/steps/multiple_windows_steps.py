from behave import when, then

from pages.multiple_window_page import MultipleWindowsPage
from pages.new_window_page import NewWindowPage


def _get_multiple_windows_page(context) -> MultipleWindowsPage:
    multiple_windows_page: MultipleWindowsPage = context.page_factory.get_page(MultipleWindowsPage)
    multiple_windows_page.wait_for_page_to_load()
    return multiple_windows_page


def _get_new_window_page(context) -> NewWindowPage:
    new_window_page: NewWindowPage = context.page_factory.get_page(NewWindowPage)
    new_window_page.wait_for_page_to_load()
    return new_window_page


@when("the user opens a new tab")
def step_open_new_tab(context):
    multiple_windows_page = _get_multiple_windows_page(context)
    # Pass the method itself (no parentheses): open_in_new_tab runs it inside expect_page() to catch the new tab
    context.browser.open_in_new_tab(multiple_windows_page.click_here)


@when("the user closes the new tab and returns to the original tab")
def step_close_new_tab(context):
    context.browser.window.close_current_window()
    context.browser.window.switch_to_first_window()


@then("the number of open tabs is {expected_count:d}")
def step_verify_tabs_count(context, expected_count):
    actual_count = context.browser.window.get_windows_count()
    assert actual_count == expected_count, f"Expected {expected_count} open tabs, Actual: {actual_count}"


@then('the new tab heading is "{expected_heading}"')
def step_verify_new_tab_heading(context, expected_heading):
    actual_heading = _get_new_window_page(context).get_heading_text()
    assert actual_heading == expected_heading, f"Expected heading: '{expected_heading}', Actual: '{actual_heading}'"


@then('the original tab heading is "{expected_heading}"')
def step_verify_original_tab_heading(context, expected_heading):
    actual_heading = _get_multiple_windows_page(context).get_heading_text()
    assert actual_heading == expected_heading, f"Expected heading: '{expected_heading}', Actual: '{actual_heading}'"
