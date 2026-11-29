
import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage
from pages.basic_auth_page import BasicAuthPage


SUCCESS_AUTH_MSG = "Congratulations! You must have the proper credentials."


@pytest.mark.basic_auth
class TestBasicAuth:

    def test_basic_auth(self, browser: Browser, set_basic_auth):

        # Open application
        browser.open_url(TEST_APP_URL)

        # Verify Main Page
        main_page = MainPage(browser.page)
        main_page.wait_for_page_to_load()
        assert main_page.is_page_open() is True

        # Navigate to Basic Auth
        main_page.click_navigation_link("Basic Auth")

        # Verify Basic Auth Page
        basic_auth_page = BasicAuthPage(browser.page)
        basic_auth_page.wait_for_page_to_load()
        assert basic_auth_page.is_page_open() is True

        # Verify successful authentication message
        actual_message = basic_auth_page.get_success_message()
        assert actual_message == SUCCESS_AUTH_MSG
