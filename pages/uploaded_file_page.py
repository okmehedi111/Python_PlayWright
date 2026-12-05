
from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


HEADING_TEXT = "File Uploaded!"


class UploadedFilePage(BasePage):

    def __init__(self, page: Page):
        unique_element = Label(
            page,
            page.get_by_role("heading", name=HEADING_TEXT),
            "Uploaded File Page Header"
        )

        super().__init__(page, unique_element, "Uploaded File Page")

        self._uploaded_file = Label(
            page,
            page.locator("#uploaded-files"),
            "Uploaded File Name"
        )

    def get_uploaded_file_name(self) -> str:
        return self._uploaded_file.get_text()
