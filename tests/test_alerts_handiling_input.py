import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage
from pages.javascript_alerts_page import JavascriptAlertsPage

INPUT_TEXT = "Hello"

@pytest.mark.alerts_page_input
class TestAlertsHandlingInput:

    def test_successful_message_in_alerts_input(self, browser: Browser):

        # Open application
        browser.open_url(TEST_APP_URL)
        # Verify Main Page
        main_page = MainPage(browser.page)
        main_page.wait_for_page_to_load()
        assert main_page.is_page_open() is True
        # Navigate to JavaScript Alerts
        main_page.click_navigation_link("JavaScript Alerts")
        # Verify JavaScript Alerts Page
        alerts_page = JavascriptAlertsPage(browser.page)
        alerts_page.wait_for_page_to_load()
        assert alerts_page.is_page_open() is True
        # Register the handler BEFORE triggering the prompt
        browser.dialog.register_dialog_handler(
            browser.dialog.type_and_accept,
            prompt_text=INPUT_TEXT
        )
        # Trigger the prompt (this is the step that was missing)
        alerts_page.click_js_prompt_button()
        # Verify result
        actual_message = alerts_page.get_result_text()
        assert actual_message == f"You entered: {INPUT_TEXT}"