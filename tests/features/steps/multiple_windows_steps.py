from behave import when, then

from pages.multiple_window_page import MultipleWindowsPage
from pages.new_window_page import NewWindowPage


@then('the "Multiple Windows" page is open')
def step_multiple_windows_page_is_open(context):
    multiple_windows_page: MultipleWindowsPage = context.page_factory.get_page(MultipleWindowsPage)
    multiple_windows_page.wait_for_page_to_load()
    assert multiple_windows_page.is_page_open() is True


@when('the user clicks on the "Click Here" link to open a new window')
def step_open_new_window(context):
    multiple_windows_page: MultipleWindowsPage = context.page_factory.get_page(MultipleWindowsPage)
    # Pass the method itself (no parentheses): open_in_new_tab runs it
    # inside expect_page() so the new tab is caught
    context.browser.open_in_new_tab(multiple_windows_page.click_here)


@then('the "New Window" page is open')
def step_new_window_page_is_open(context):
    new_window_page: NewWindowPage = context.page_factory.get_page(NewWindowPage)
    new_window_page.wait_for_page_to_load()
    assert new_window_page.is_page_open() is True


@then('the new window displays the text "{expected_text}"')
def step_verify_new_window_text(context, expected_text):
    new_window_page: NewWindowPage = context.page_factory.get_page(NewWindowPage)
    actual_text = new_window_page.get_new_window_text()
    assert actual_text == expected_text, (
        f"Expected new window text: '{expected_text}', Actual: '{actual_text}'"
    )