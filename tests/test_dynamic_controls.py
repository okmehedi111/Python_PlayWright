import uuid
import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage
from pages.dynamic_controls_page import DynamicControlsPage


@pytest.mark.dynamic_controls
class TestDynamicControls:

    def test_dynamic_controls(self, browser: Browser):

        # Step 1: Open website
        browser.open_url(TEST_APP_URL)

        # Step 2: Verify Main Page
        main_page = MainPage(browser.page)
        main_page.wait_for_page_to_load()
        assert main_page.is_page_open() is True

        # Step 3: Navigate to Dynamic Controls
        main_page.click_navigation_link("Dynamic Controls")

        # Step 4: Verify Dynamic Controls Page
        dynamic_controls_page = DynamicControlsPage(browser.page)
        dynamic_controls_page.wait_for_page_to_load()
        assert dynamic_controls_page.is_page_open() is True

        # Step 5: Click Enable button
        dynamic_controls_page.click_enable_button()

        # Step 6: Wait for enable message
        dynamic_controls_page.wait_for_enable_message()

        # Step 7: Wait until input becomes enabled
        dynamic_controls_page.wait_for_input_enabled()

        # Step 8: Generate random string
        random_string = str(uuid.uuid4())

        # Step 9: Enter random string into input
        dynamic_controls_page.enter_text(random_string)

        # Step 10: Verify input value
        actual_value = dynamic_controls_page.get_input_value()

        assert actual_value == random_string, (
            f"Expected input value: {random_string}, "
            f"Actual input value: {actual_value}"
        )
