from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.button import Button
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


HEADING_TEXT = "Secure Area"
LOGOUT_LINK_NAME = "Logout"


class SecureAreaPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name=HEADING_TEXT, level=2),
                               "Secure Area Page Header")
        super().__init__(page, unique_element, "Secure Area Page")
        self._logout_button = Button(page, page.get_by_role("link", name=LOGOUT_LINK_NAME), "Logout button")

    def is_logout_button_displayed(self) -> bool:
        return self._logout_button.state.is_displayed()

    @step("Click logout button")
    def click_logout_button(self) -> None:
        self._logout_button.click()
