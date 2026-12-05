from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.elements_list import ElementsList
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

EXAMPLE_LINKS_LOCATOR = "#content ul a"
HEADING_LEVEL = 1


class MainPage(BasePage):
    def __init__(self, page: Page):
        self._heading = Label(page, page.get_by_role("heading", level=HEADING_LEVEL), "Main Page Header")
        super().__init__(page, self._heading, "Main Page")
        self._example_links = ElementsList(page, EXAMPLE_LINKS_LOCATOR, "Example links", Label)

    def _navigation_link(self, text: str) -> Label:
        return Label(self.page, self.page.get_by_role("link", name=text, exact=True), f"Navigation link: {text}")

    def get_heading_text(self) -> str:
        return self._heading.get_text()

    def get_example_links_count(self) -> int:
        return self._example_links.count()

    @step("Click navigation link '{navigation_text}'")
    def click_navigation_link(self, navigation_text: str) -> None:
        self._navigation_link(navigation_text).click()
