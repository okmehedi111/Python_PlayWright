from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.dropdown import Dropdown
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

DROPDOWN_LOCATOR = "#dropdown"
HEADING_TEXT = "Dropdown List"


class DropdownPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name=HEADING_TEXT), "Dropdown Page Header")
        super().__init__(page, unique_element, "Dropdown Page")
        self._dropdown = Dropdown(page, DROPDOWN_LOCATOR, "Dropdown")

    @step("Select '{option_text}' in the dropdown")
    def select_option(self, option_text: str) -> None:
        self._dropdown.select_option(option_text)

    def get_selected_text(self) -> str:
        return self._dropdown.get_selected_text()

    def get_selected_value(self) -> str:
        return self._dropdown.get_selected_value()

    def is_option_enabled(self, option_text: str) -> bool:
        return self._dropdown.is_option_enabled(option_text)
