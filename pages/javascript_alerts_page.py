from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.button import Button
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

RESULT_LOCATOR = "#result"
HEADING_TEXT = "JavaScript Alerts"
CLICK_FOR_JS_ALERT_BUTTON_NAME = "Click for JS Alert"
CLICK_FOR_JS_CONFIRM_BUTTON_NAME = "Click for JS Confirm"
CLICK_FOR_JS_PROMPT_BUTTON_NAME = "Click for JS Prompt"


class JavascriptAlertsPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name=HEADING_TEXT),
                               "JavaScript Alerts Page Header")
        super().__init__(page, unique_element, "JavaScript Alerts Page")
        self._js_alert_button = Button(page, page.get_by_role("button", name=CLICK_FOR_JS_ALERT_BUTTON_NAME),
                                       "JS Alert button")
        self._js_confirm_button = Button(page, page.get_by_role("button", name=CLICK_FOR_JS_CONFIRM_BUTTON_NAME),
                                         "JS Confirm button")
        self._js_prompt_button = Button(page, page.get_by_role("button", name=CLICK_FOR_JS_PROMPT_BUTTON_NAME),
                                        "JS Prompt button")
        self._result_label = Label(page, RESULT_LOCATOR, "Result message")

    @step("Click the JS Alert button")
    def click_js_alert_button(self) -> None:
        self._js_alert_button.click()

    @step("Click the JS Confirm button")
    def click_js_confirm_button(self) -> None:
        self._js_confirm_button.click()

    @step("Click the JS Prompt button")
    def click_js_prompt_button(self) -> None:
        self._js_prompt_button.click()

    def get_result_text(self) -> str:
        return self._result_label.get_text()
