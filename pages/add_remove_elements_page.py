from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.button import Button
from framework.ui.elements.elements_list import ElementsList
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

DELETE_BUTTONS_LOCATOR = "#elements button"
HEADING_TEXT = "Add/Remove Elements"
ADD_ELEMENT_BUTTON_NAME = "Add Element"


class AddRemoveElementsPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name=HEADING_TEXT),
                               "Add/Remove Elements Page Header")
        super().__init__(page, unique_element, "Add/Remove Elements Page")
        self._add_button = Button(page, page.get_by_role("button", name=ADD_ELEMENT_BUTTON_NAME), "Add Element button")
        self._delete_buttons = ElementsList(page, DELETE_BUTTONS_LOCATOR, "Delete buttons", Button)

    @step("Add {count} elements")
    def add_elements(self, count: int) -> None:
        for _ in range(count):
            self._add_button.click()

    @step("Delete {count} elements")
    def delete_elements(self, count: int) -> None:
        for _ in range(count):
            self._delete_buttons.get_list_of_elements()[0].click()

    def get_delete_buttons_count(self) -> int:
        return self._delete_buttons.count()
