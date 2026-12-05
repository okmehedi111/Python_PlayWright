from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.checkbox import Checkbox
from framework.ui.elements.elements_list import ElementsList
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

CHECKBOXES_LOCATOR = "#checkboxes input[type='checkbox']"
HEADING_TEXT = "Checkboxes"


class CheckboxesPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name=HEADING_TEXT), "Checkboxes Page Header")
        super().__init__(page, unique_element, "Checkboxes Page")
        self._checkboxes = ElementsList(page, CHECKBOXES_LOCATOR, "Checkboxes", Checkbox)

    def _get_checkbox(self, number: int) -> Checkbox:
        """Returns the checkbox by its human-friendly number (starting from 1)."""
        return self._checkboxes.get_list_of_elements()[number - 1]

    def is_checkbox_checked(self, number: int) -> bool:
        return self._get_checkbox(number).is_checked()

    @step("Click all checkboxes")
    def click_all_checkboxes(self) -> None:
        for checkbox in self._checkboxes.get_list_of_elements():
            checkbox.click()
