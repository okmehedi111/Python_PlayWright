import re
from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.elements.input import Input
from framework.ui.elements.frame import Frame
from framework.ui.pages.base_page import BasePage


class IframePage(BasePage):

    def __init__(self, page: Page):
        unique_element = Label(
            page,
            page.get_by_role(
                "heading",
                name=re.compile(r"An iFrame containing the TinyMCE", re.IGNORECASE)
            ),
            "iFrame Page Header"
        )

        super().__init__(page, unique_element, "iFrame Page")

        self._iframe = Frame(
            page,
            page.locator("#mce_0_ifr"),
            "TinyMCE iFrame"
        )

        iframe_body_locator = self._iframe.locator.content_frame.locator("body")

        self._iframe_input = Input(
            page,
            iframe_body_locator,
            "iFrame Text Editor"
        )

        self._iframe_text = Label(
            page,
            iframe_body_locator,
            "iFrame Text Content"
        )

    def type_text_in_iframe(self, text: str) -> None:
        self._iframe_input.type_text_with_clear(text)

    def get_iframe_text(self) -> str:
        return self._iframe_text.get_text()
