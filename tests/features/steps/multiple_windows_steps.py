from behave import when, then

from pages.multiple_window_page import MultipleWindowsPage
from pages.new_window_page import NewWindowPage


@when("the user opens a new tab")
def step_open_new_tab(context):
    multiple_windows_page = context.page_factory.get_loaded_page(MultipleWindowsPage)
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
    actual_heading = context.page_factory.get_loaded_page(NewWindowPage).get_heading_text()
    assert actual_heading == expected_heading, f"Expected heading: '{expected_heading}', Actual: '{actual_heading}'"


@then('the original tab heading is "{expected_heading}"')
def step_verify_original_tab_heading(context, expected_heading):
    actual_heading = context.page_factory.get_loaded_page(MultipleWindowsPage).get_heading_text()
    assert actual_heading == expected_heading, f"Expected heading: '{expected_heading}', Actual: '{actual_heading}'"
