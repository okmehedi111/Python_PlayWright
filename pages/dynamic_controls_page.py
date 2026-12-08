from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.label import Label
from framework.ui.elements.button import Button
from framework.ui.elements.input import Input
from framework.ui.pages.base_page import BasePage


class DynamicControlsPage(BasePage):

    def __init__(self, page: Page):

        unique_element = Label(
            page,
            page.get_by_role("heading", name="Dynamic Controls"),
            "Dynamic Controls Page Header"
        )

        super().__init__(page, unique_element, "Dynamic Controls Page")

        self._enable_button = Button(
            page,
            page.get_by_role("button", name="Enable"),
            "Enable Button"
        )

        self._input_field = Input(
            page,
            page.locator("#input-example input"),
            "Input Field"
        )

        self._message = Label(
            page,
            page.locator("#message"),
            "Enable Message"
        )

    @step("Click enable button")
    def click_enable_button(self) -> None:
        self._enable_button.click()

    @step("Wait for message to be displayed")
    def wait_for_enable_message(self) -> None:
        self._message.state.wait_for_displayed()

    @step("Wait for input field enabled")
    def wait_for_input_enabled(self) -> None:
        self._input_field.state.wait_for_enabled()

    def enter_text(self, text: str) -> None:
        self._input_field.type_text_with_clear(text)

    def get_input_value(self) -> str:
        return self._input_field.get_value()