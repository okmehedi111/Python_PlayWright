import pytest
from configs.settings import TEST_APP_URL
from pages.main_page import MainPage
from pages.javascript_alerts_page import JavascriptAlertsPage
from framework.ui.browser.browser import Browser

INPUT_TEXT = "Hello"

class TestAlertsHanlingInput():
    def test_successfull_message_in_alerts_input(self,browser: Browser):
        browser.open_url(TEST_APP_URL)
        main_page = MainPage(browser.page)
        main_page.click_navigation_link("JavaScript Alerts")

        alerts_page = JavascriptAlertsPage(browser.page)
        alerts_page.wait_for_page_to_load()
        assert alerts_page.is_page_open() is True

        browser.dialog.register_dialog_handler(
            browser.dialog.type_and_accept,
            prompt_text= INPUT_TEXT
        )





