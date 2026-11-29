from playwright.sync_api import Page
from framework.ui.elements.label import Label
from framework.ui.elements.button import Button
from framework.ui.elements.input import Input
from framework.ui.pages.base_page import BasePage


class JavascriptAlertsPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name="JavaScript Alerts"), "JavaScript Alerts Page Header")
        super().__init__(page, unique_element, "JavaScript Alerts Page")
        self._js_prompt_button = Button(
            page,page.get_by_role("button", name="Click for JS Prompt"), "JS Prompt Button" )
        self._result_label = Label(
            page,
            page.locator("#result"),
            "Prompt Result"
        )

    def click_js_prompt_button(self) -> None:
        self._js_prompt_button.click()


    def get_result_text(self) -> str:
        return self._result_label.get_text()


