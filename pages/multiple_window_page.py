from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class MultipleWindowsPage(BasePage):
    def __init__(self, page: Page):
        self._heading = Label(page, page.get_by_role("heading", name="Opening a new window"),
                              "Multiple Windows Page Header")
        super().__init__(page, self._heading, "Multiple Windows Page")
        self._click_here_link = Label(page, page.get_by_role("link", name="Click Here"), "Click Here link")

    def get_heading_text(self) -> str:
        return self._heading.get_text()

    @step("Click 'Click Here' link")
    def click_here(self) -> None:
        self._click_here_link.click()
