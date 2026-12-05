from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.input import Input
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

INPUT_LOCATOR = "#target"
RESULT_LOCATOR = "#result"
HEADING_TEXT = "Key Presses"


class KeyPressesPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name=HEADING_TEXT), "Key Presses Page Header")
        super().__init__(page, unique_element, "Key Presses Page")
        self._input = Input(page, INPUT_LOCATOR, "Key input field")
        self._result = Label(page, RESULT_LOCATOR, "Key press result")

    @step("Focus the input field")
    def focus_input_field(self) -> None:
        self._input.click()

    def get_result_text(self) -> str:
        return self._result.get_text()
