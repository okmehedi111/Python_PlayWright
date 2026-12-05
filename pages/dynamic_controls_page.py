from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.button import Button
from framework.ui.elements.checkbox import Checkbox
from framework.ui.elements.input import Input
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

CHECKBOX_LOCATOR = "#checkbox input"
INPUT_FIELD_LOCATOR = "#input-example input"
MESSAGE_LOCATOR = "#message"
HEADING_TEXT = "Dynamic Controls"
REMOVE_BUTTON_NAME = "Remove"
ENABLE_BUTTON_NAME = "Enable"


class DynamicControlsPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name=HEADING_TEXT),
                               "Dynamic Controls Page Header")
        super().__init__(page, unique_element, "Dynamic Controls Page")
        self._checkbox = Checkbox(page, CHECKBOX_LOCATOR, "Checkbox")
        self._remove_button = Button(page, page.get_by_role("button", name=REMOVE_BUTTON_NAME, exact=True),
                                     "Remove button")
        self._enable_button = Button(page, page.get_by_role("button", name=ENABLE_BUTTON_NAME, exact=True),
                                     "Enable button")
        self._input_field = Input(page, INPUT_FIELD_LOCATOR, "Input field")

    @step("Remove the checkbox and wait until it disappears")
    def remove_checkbox(self) -> None:
        self._remove_button.click()
        self._checkbox.state.wait_for_exist(expected=False)

    def is_checkbox_displayed(self) -> bool:
        return self._checkbox.state.is_displayed()

    @step("Enable the input field and wait until it becomes enabled")
    def enable_input_field(self) -> None:
        self._enable_button.click()
        self._input_field.state.wait_for_enabled()

    def is_input_field_enabled(self) -> bool:
        return self._input_field.state.is_enabled()

    @step("Enter text '{text}' in the input field")
    def enter_text(self, text: str) -> None:
        self._input_field.type_text_with_clear(text)

    def get_input_value(self) -> str:
        return self._input_field.get_value()

    def is_message_displayed(self, expected_message: str) -> bool:
        """Waits for the status message with the given text (the previous message may still be shown)."""
        message = Label(self.page, self.page.locator(MESSAGE_LOCATOR, has_text=expected_message),
                        f"Message '{expected_message}'")
        message.state.wait_for_displayed(no_throw=True)
        return message.state.is_displayed()
