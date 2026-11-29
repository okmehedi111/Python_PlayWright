import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage
from pages.iframe_page import IframePage


INPUT_TEXT = "test"


@pytest.mark.iframe
class TestIframe:

    def test_iframe(self, browser: Browser):

        # Open application
        browser.open_url(TEST_APP_URL)

        # Verify Main Page
        main_page = MainPage(browser.page)
        main_page.wait_for_page_to_load()
        assert main_page.is_page_open() is True

        # Navigate to Frames
        main_page.click_navigation_link("Frames")

        # Navigate to iFrame
        main_page.click_navigation_link("iFrame")

        # Verify iFrame Page
        iframe_page = IframePage(browser.page)
        iframe_page.wait_for_page_to_load()
        assert iframe_page.is_page_open() is True

        # Enter text inside iframe
        iframe_page.type_text_in_iframe(INPUT_TEXT)

        # Verify entered text
        actual_text = iframe_page.get_iframe_text()
        assert actual_text == INPUT_TEXT
