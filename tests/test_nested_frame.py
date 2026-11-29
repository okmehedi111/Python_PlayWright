import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser

from pages.main_page import MainPage
from pages.nested_frames import NestedFramesPage


LEFT_FRAME_TEXT = "LEFT"
RIGHT_FRAME_TEXT = "RIGHT"


@pytest.mark.nested_frames
class TestNestedFrames:

    def test_check_text_in_frames(self, browser: Browser):

        # Open application
        browser.open_url(TEST_APP_URL)

        # Verify Main Page
        main_page = MainPage(browser.page)
        main_page.wait_for_page_to_load()
        assert main_page.is_page_open() is True

        # Navigate to Frames
        main_page.click_navigation_link("Frames")

        # Navigate to Nested Frames
        main_page.click_navigation_link("Nested Frames")

        # Verify Nested Frames Page
        nested_frames_page = NestedFramesPage(browser.page)
        nested_frames_page.wait_for_page_to_load()
        assert nested_frames_page.is_page_open() is True

        # Verify Left Frame text
        actual_left_text = nested_frames_page.get_left_frame_text()
        assert actual_left_text == LEFT_FRAME_TEXT

        # Verify Right Frame text
        actual_right_text = nested_frames_page.get_right_frame_text()
        assert actual_right_text == RIGHT_FRAME_TEXT
