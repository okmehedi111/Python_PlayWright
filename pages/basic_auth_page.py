
from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class BasicAuthPage(BasePage):

    def __init__(self, page: Page):
        unique_element = Label(
            page,
            page.get_by_role("heading", name="Basic Auth"),
            "Basic Auth Page Header"
        )

        super().__init__(page, unique_element, "Basic Auth Page")

        self._success_message = Label(
            page,
            page.locator(".example p"),
            "Basic Auth Success Message"
        )

    def get_success_message(self) -> str:
        return self._success_message.get_text()
