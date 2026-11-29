from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class FileDownloadPage(BasePage):

    def __init__(self, page: Page, file_name: str):
        unique_element = Label(
            page,
            page.get_by_role("heading", name="File Downloader"),
            "File Download Page Header"
        )

        super().__init__(page, unique_element, "File Download Page")

        self._file_link = Label(
            page,
            page.get_by_role("link", name=file_name, exact=True),
            "Download File Link"
        )

    def click_file_link(self) -> None:
        self._file_link.click()