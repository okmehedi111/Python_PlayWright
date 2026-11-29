import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser

from pages.main_page import MainPage
from pages.multiple_window_page import MultipleWindowsPage
from pages.new_window_page import NewWindowPage


NEW_WINDOW_TEXT = "New Window"


@pytest.mark.multiple_windows
class TestMultipleWindows:

    def test_new_window_text_is_displayed(self, browser: Browser):

        # Open application
        browser.open_url(TEST_APP_URL)

        # Verify Main Page
        main_page = MainPage(browser.page)
        main_page.wait_for_page_to_load()
        assert main_page.is_page_open() is True

        # Navigate to Multiple Windows
        main_page.click_navigation_link("Multiple Windows")

        # Verify Multiple Windows Page
        multiple_windows_page = MultipleWindowsPage(browser.page)
        multiple_windows_page.wait_for_page_to_load()
        assert multiple_windows_page.is_page_open() is True

        # Open new window
        browser.open_in_new_tab(multiple_windows_page.click_here)

        # Verify New Window Page
        new_window_page = NewWindowPage(browser.page)
        new_window_page.wait_for_page_to_load()
        assert new_window_page.is_page_open() is True

        # Verify New Window text
        actual_text = new_window_page.get_new_window_text()
        assert actual_text == NEW_WINDOW_TEXT
