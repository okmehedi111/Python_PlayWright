
import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage
from pages.javascript_alerts_page import JavascriptAlertsPage

RESULT_MESSAGE = "You clicked: Cancel"

@pytest.mark.alerts
class TestAlertsHandling:

    def test_alert_handling_dismiss(self, browser: Browser):

        browser.open_url(TEST_APP_URL)
        main_page = MainPage(browser.page)
        main_page.wait_for_page_to_load()

        # Navigate to JavaScript Alerts
        main_page.click_navigation_link("JavaScript Alerts")

        # Initialize JavaScript Alerts Page
        alerts_page = JavascriptAlertsPage(browser.page)
        alerts_page.wait_for_page_to_load()

        # Dismiss JavaScript Confirm dialog
        browser.dialog.register_dialog_handler(browser.dialog.dismiss)
        alerts_page.click_js_confirm_button()

        # Verify result
        actual_message = alerts_page.get_result_text()
        assert actual_message == RESULT_MESSAGE
