from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class FileDownloadPage(BasePage):

    def __init__(self, page: Page):
        unique_element = Label(
            page,
            page.get_by_role("heading", name="File Downloader"),
            "File Download Page Header"
        )

        super().__init__(page, unique_element, "File Download Page")

    @step("Click download link '{file_name}'")
    def click_file_link(self, file_name: str) -> None:
        file_link = Label(
            self.page,
            self.page.get_by_role("link", name=file_name, exact=True),
            f"Download link: {file_name}"
        )
        file_link.click()