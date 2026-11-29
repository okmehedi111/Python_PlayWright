import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.login_page import LoginPage

FAILURE_LOGIN_MSG = "Your username is invalid!"


@pytest.mark.login
class TestFailureLogin:

    def test_failure_login(self, browser: Browser):

        # Open Login page directly
        browser.open_url(TEST_APP_URL.rstrip("/") + "/login")

        # Verify Login Page
        login_page = LoginPage(browser.page)
        login_page.wait_for_page_to_load()
        assert login_page.is_page_open() is True

        # Submit empty credentials
        login_page.click_login_button()

        # Verify failure message
        actual_message = login_page.get_flash_message_text()
        assert FAILURE_LOGIN_MSG.lower() in actual_message.lower()