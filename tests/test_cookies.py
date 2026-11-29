import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage


@pytest.mark.test_cookie
class TestCookies:

    def test_cookies(self, browser: Browser):

        # Step 1: Open the website
        browser.open_url(TEST_APP_URL)

        # Step 2: Verify Main Page
        main_page = MainPage(browser.page)
        main_page.wait_for_page_to_load()
        assert main_page.is_page_open() is True

        # Step 3: Get browser context
        context = browser.page.context

        # Step 4: Add a cookie
        context.add_cookies([
            {
                "name": "testKey",
                "value": "testValue",
                "url": TEST_APP_URL
            }
        ])

        # Step 5: Get all cookies
        cookies = context.cookies()

        # Step 6: Find our cookie
        test_cookie = next(
            cookie for cookie in cookies
            if cookie["name"] == "testKey"
        )

        # Step 7: Verify cookie value
        assert test_cookie["value"] == "testValue"

        # Step 8: Clear cookies
        context.clear_cookies()

        # Step 9: Get cookies again
        cookies = context.cookies()

        # Step 10: Verify our cookie was removed
        assert not any(
            cookie for cookie in cookies
            if cookie["name"] == "testKey"
        )