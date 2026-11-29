import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage
from pages.file_download_page import FileDownloadPage


@pytest.mark.file_download
class TestFileDownload:

    def test_file_download(
        self,
        browser: Browser,
        test_file_name,
        download_dir,
        cleanup_download_dir
    ):

        # Step 1: Open the website
        browser.open_url(TEST_APP_URL)

        # Step 2: Verify Main Page
        main_page = MainPage(browser.page)
        main_page.wait_for_page_to_load()
        assert main_page.is_page_open() is True

        # Step 3: Navigate to File Download
        main_page.click_navigation_link("File Download")

        # Step 4: Verify File Download Page
        file_download_page = FileDownloadPage(
            browser.page,
            test_file_name
        )

        file_download_page.wait_for_page_to_load()
        assert file_download_page.is_page_open() is True

        # Step 5: Create the download directory
        download_dir.mkdir(parents=True, exist_ok=True)

        # Step 6: Prepare the downloaded file path
        downloaded_file_path = download_dir / test_file_name

        # Step 7: Download the file
        with browser.page.expect_download() as download_info:
            file_download_page.click_file_link()

        download = download_info.value
        download.save_as(downloaded_file_path)

        # Step 8: Verify that the file exists
        assert downloaded_file_path.exists(), (
            f"Downloaded file does not exist: {downloaded_file_path}"
        )