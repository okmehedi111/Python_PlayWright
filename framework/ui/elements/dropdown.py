from typing import Union

from playwright.sync_api import Locator, Page

from framework.ui.constants.elements import ElementType
from framework.ui.decorators.decorators import action
from framework.ui.elements.base_element import BaseElement

SELECTED_OPTION_LOCATOR = "option:checked"
OPTION_ROLE = "option"


class Dropdown(BaseElement):

    def __init__(self, page: Page, locator: Union[Locator, str], name: str):
        super().__init__(page, locator, name, ElementType.DROPDOWN)

    @action("Select option '{option}' in {element}")
    def select_option(self, option: str) -> None:
        """Selects the option by its visible text or value."""
        self.locator.select_option(option)

    def get_selected_text(self) -> str:
        """Returns the visible text of the currently selected option."""
        return self.find_child_locator(SELECTED_OPTION_LOCATOR).inner_text()

    def get_selected_value(self) -> str:
        """Returns the value of the currently selected option."""
        return self.locator.input_value()

    def is_option_enabled(self, option_text: str) -> bool:
        """Checks whether the option with the given visible text is enabled."""
        return self.locator.get_by_role(OPTION_ROLE, name=option_text, exact=True).is_enabled()
