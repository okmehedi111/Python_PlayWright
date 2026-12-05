from playwright.sync_api import Page

from framework.ui.constants.timeouts import Timeouts
from framework.ui.decorators.decorators import step
from framework.ui.elements.button import Button
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

LOADING_INDICATOR_LOCATOR = "#loading"
RESULT_TEXT_LOCATOR = "#finish h4"
HEADING_TEXT = "Dynamically Loaded Page Elements"
START_BUTTON_NAME = "Start"


class DynamicLoadingPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name=HEADING_TEXT),
                               "Dynamic Loading Page Header")
        super().__init__(page, unique_element, "Dynamic Loading Page")
        self._start_button = Button(page, page.get_by_role("button", name=START_BUTTON_NAME), "Start button")
        self._loading_indicator = Label(page, LOADING_INDICATOR_LOCATOR, "Loading indicator")
        self._result_text = Label(page, RESULT_TEXT_LOCATOR, "Loaded text")

    @step("Click Start button")
    def click_start_button(self) -> None:
        self._start_button.click()

    @step("Wait for the loading indicator to appear and disappear")
    def wait_for_loading_to_complete(self) -> None:
        self._loading_indicator.state.wait_for_displayed(timeout=Timeouts.WAIT_LOADER_APPEAR)
        self._loading_indicator.state.wait_for_displayed(timeout=Timeouts.WAIT_LOADER_DISAPPEAR, expected=False)

    def get_result_text(self) -> str:
        self._result_text.state.wait_for_displayed()
        return self._result_text.get_text()
