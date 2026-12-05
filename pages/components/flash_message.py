from playwright.sync_api import Page

from framework.ui.elements.label import Label

ERROR_FLASH_LOCATOR = "#flash.error"
SUCCESS_FLASH_LOCATOR = "#flash.success"


class FlashMessage:
    """Red/green notification banner that is shared by several pages of the application."""

    def __init__(self, page: Page):
        self._error = Label(page, ERROR_FLASH_LOCATOR, "Error flash message")
        self._success = Label(page, SUCCESS_FLASH_LOCATOR, "Success flash message")

    def get_error_text(self) -> str:
        self._error.state.wait_for_displayed()
        return self._error.get_text()

    def get_success_text(self) -> str:
        self._success.state.wait_for_displayed()
        return self._success.get_text()
