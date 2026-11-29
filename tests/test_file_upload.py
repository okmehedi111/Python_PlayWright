import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser

from pages.main_page import MainPage
from pages.file_upload_page import FileUploadPage
from pages.uploaded_file_page import UploadedFilePage


@pytest.mark.file_upload
class TestFileUpload:

    def test_file_upload(self, browser: Browser, file_for_upload):

        # Open application
        browser.open_url(TEST_APP_URL)

        # Verify Main Page
        main_page = MainPage(browser.page)
        main_page.wait_for_page_to_load()
        assert main_page.is_page_open() is True

        # Navigate to File Upload
        main_page.click_navigation_link("File Upload")

        # Verify File Upload Page
        file_upload_page = FileUploadPage(browser.page)
        file_upload_page.wait_for_page_to_load()
        assert file_upload_page.is_page_open() is True

        # Upload file
        file_upload_page.upload_file(file_for_upload)
        file_upload_page.click_upload_button()

        # Verify Uploaded File Page
        uploaded_file_page = UploadedFilePage(browser.page)
        uploaded_file_page.wait_for_page_to_load()
        assert uploaded_file_page.is_page_open() is True

        # Verify uploaded file name
        expected_file_name = file_for_upload.name
        actual_file_name = uploaded_file_page.get_uploaded_file_name()

        assert actual_file_name == expected_file_name
