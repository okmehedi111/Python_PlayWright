import json
import logging
import os
from enum import Enum
from typing import Dict

import allure
from allure_commons.types import AttachmentType
from behave.model_core import Status
from playwright.sync_api import sync_playwright

from configs.settings import DEFAULT_CONFIGURATION_FILE, PROJECT_ROOT_DIR, TEST_APP_URL
from framework.logger import logger
from framework.ui.browser.browser import Browser
from framework.ui.browser.window import DEFAULT_VIEWPORT_SIZE
from framework.ui.constants.timeouts import Timeouts


class BrowserType(Enum):
    CHROMIUM = "chromium"
    FIREFOX = "firefox"
    WEBKIT = "webkit"


def _get_browser(playwright: sync_playwright, browser_type: BrowserType, headless: bool = False) -> Browser:
    browser_map = {
        BrowserType.FIREFOX: playwright.firefox,
        BrowserType.WEBKIT: playwright.webkit,
        BrowserType.CHROMIUM: playwright.chromium
    }
    browser = browser_map.get(browser_type, playwright.chromium)
    browser_instance = browser.launch(headless=headless)
    # A fixed viewport makes window.screen report that viewport, so "maximize" would change nothing.
    viewport_options = {"viewport": DEFAULT_VIEWPORT_SIZE} if headless else {"no_viewport": True}
    context = browser_instance.new_context(**viewport_options)
    context.set_default_timeout(Timeouts.WAIT_PAGE_LOAD)

    page = context.new_page()

    custom_browser = Browser(page)
    return custom_browser


def before_all(context):
    """Setup environment before all tests (similar to pytest_configure)."""
    allure_dir = PROJECT_ROOT_DIR.joinpath(context.config.userdata.get("allure_report_dir", "allure-results")).resolve()
    os.makedirs(allure_dir, exist_ok=True)

    userdata = context.config.userdata
    context.browser_type = userdata.get('browser', BrowserType.CHROMIUM.value)
    context.headless = userdata.getbool('headless', False)
    config_file = userdata.get('config', DEFAULT_CONFIGURATION_FILE)

    logger.setup_logger()
    logging.info("Test logging successfully configured for test execution.")

    context.test_config = parse_config(config_file)
    context.playwright = sync_playwright().start()


def after_all(context):
    if hasattr(context, 'playwright') and context.playwright:
        context.playwright.stop()


class PageFactory:
    def __init__(self, browser: Browser):
        self._browser = browser
        self._pages = {}

    def get_page(self, page_class):
        key = (page_class.__name__, id(self._browser.page))
        if key not in self._pages:
            self._pages[key] = page_class(self._browser.page)
        return self._pages[key]

    def get_loaded_page(self, page_class):
        """Return the page object and wait until its unique element is displayed."""
        page = self.get_page(page_class)
        page.wait_for_page_to_load()
        return page


def before_scenario(context, scenario):
    """Setup environment before each scenario."""
    context.browser = _get_browser(
        context.playwright,
        BrowserType(context.browser_type),
        context.headless
    )
    context.page_factory = PageFactory(context.browser)

    context.browser.open_url(TEST_APP_URL)


def after_scenario(context, scenario):
    """Teardown environment after each scenario."""
    if hasattr(context, 'browser') and context.browser:
        context.browser.page.close()
        context.browser.page.context.browser.close()


def after_step(context, step):
    if step.status == Status.failed:
        if hasattr(context, "browser") and context.browser:
            allure.attach(
                context.browser.page.screenshot(),
                name="Screenshot",
                attachment_type=AttachmentType.PNG
            )


def parse_config(config_path: str = DEFAULT_CONFIGURATION_FILE) -> Dict[str, str]:
    """Parse the configuration file."""
    config_path = PROJECT_ROOT_DIR.joinpath(config_path).resolve()
    try:
        with open(config_path, "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        raise Exception(f"Configuration file not found at: {config_path}")
    return data
