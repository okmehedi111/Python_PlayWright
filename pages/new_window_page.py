from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


HEADING_TEXT = "New Window"


class NewWindowPage(BasePage):
    def __init__(self, page: Page):
        self._heading = Label(page, page.get_by_role("heading", name=HEADING_TEXT), "New Window Page Header")
        super().__init__(page, self._heading, "New Window Page")

    def get_heading_text(self) -> str:
        return self._heading.get_text()
