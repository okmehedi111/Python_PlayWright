from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.button import Button
from framework.ui.elements.input import Input
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


HEADING_TEXT = "Login Page"
LOGIN_BUTTON_NAME = "Login"
USERNAME_LABEL = "Username"
PASSWORD_LABEL = "Password"


class LoginPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name=HEADING_TEXT), "Login Page Header")
        super().__init__(page, unique_element, "Login Page")
        self._username_input = Input(page, page.get_by_label(USERNAME_LABEL), "Username input")
        self._password_input = Input(page, page.get_by_label(PASSWORD_LABEL), "Password input")
        self._login_button = Button(page, page.get_by_role("button", name=LOGIN_BUTTON_NAME), "Login button")

    @step("Clear login fields")
    def clear_fields(self) -> None:
        self._username_input.clear()
        self._password_input.clear()

    @step("Log in as '{username}'")
    def login(self, username: str, password: str) -> None:
        self._username_input.type_text_with_clear(username)
        self._password_input.type_secret_with_clear(password)
        self._login_button.click()
