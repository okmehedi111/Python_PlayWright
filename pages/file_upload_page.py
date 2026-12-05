
from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.elements.button import Button
from framework.ui.elements.file_uploader import FileUploader
from framework.ui.pages.base_page import BasePage


HEADING_TEXT = "File Uploader"


class FileUploadPage(BasePage):

    def __init__(self, page: Page):
        unique_element = Label(
            page,
            page.get_by_role("heading", name=HEADING_TEXT),
            "File Upload Page Header"
        )

        super().__init__(page, unique_element, "File Upload Page")

        self._file_uploader = FileUploader(
            page,
            page.locator("#file-upload"),
            "File Upload Input"
        )

        self._upload_button = Button(
            page,
            page.locator("#file-submit"),
            "Upload Button"
        )

    def upload_file(self, file_path: str) -> None:
        self._file_uploader.upload_files(file_path)

    def click_upload_button(self) -> None:
        self._upload_button.click()
