from behave import when, then

from framework.utils.config_parser import get_config_value
from pages.file_download_page import FileDownloadPage


@then("the 'File Download' page is open")
def step_file_download_page_is_open(context):
    file_download_page: FileDownloadPage = context.page_factory.get_page(FileDownloadPage)
    file_download_page.wait_for_page_to_load()
    assert file_download_page.is_page_open() is True


@when('the user downloads the test file')
def step_download_test_file(context):
    file_name = get_config_value(context.test_config, "download_file_name", required=True)

    # context.download_dir is set by the cleanup_download_dir fixture;
    # the fixture deletes the folder, so create it again
    context.download_dir.mkdir(parents=True, exist_ok=True)
    context.downloaded_file_path = context.download_dir / file_name

    file_download_page: FileDownloadPage = context.page_factory.get_page(FileDownloadPage)
    with context.browser.page.expect_download() as download_info:
        file_download_page.click_file_link(file_name)

    download_info.value.save_as(context.downloaded_file_path)


@then('the test file exists in the download folder')
def step_verify_file_downloaded(context):
    assert context.downloaded_file_path.exists(), (
        f"Downloaded file does not exist: {context.downloaded_file_path}"
    )