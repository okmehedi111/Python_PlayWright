from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class MultipleWindowsPage(BasePage):

    def __init__(self, page: Page):
        unique_element = Label(
            page,
            page.get_by_role("heading", name="Opening a new window"),
            "Multiple Windows Page Header"
        )

        super().__init__(page, unique_element, "Multiple Windows Page")

        self._click_here_link = Label(
            page,
            page.get_by_role("link", name="Click Here"),
            "Click Here Link"
        )

    def click_here(self) -> None:
        self._click_here_link.click()
