from pathlib import Path

from behave import when, then

from configs.settings import PROJECT_ROOT_DIR
from framework.utils.config_parser import get_config_value
from pages.file_upload_page import FileUploadPage

FILE_NAME_KEY = "file_for_upload"
SOURCE_DIR_KEY = "source_dir"


def _get_file_for_upload(test_config: dict) -> Path:
    """Reads file_for_upload + source_dir from configuration.json and checks that the file exists."""
    file_name = get_config_value(test_config, FILE_NAME_KEY, required=True)
    resource_dir = get_config_value(test_config, SOURCE_DIR_KEY, required=True)
    file_path = PROJECT_ROOT_DIR.joinpath(resource_dir, file_name).resolve()
    if not file_path.is_file():
        raise FileNotFoundError(f"File for upload not found: {file_path}")
    return file_path


@then("the 'File Upload' page is open")
def step_file_upload_page_is_open(context):
    file_upload_page: FileUploadPage = context.page_factory.get_loaded_page(FileUploadPage)
    assert file_upload_page.is_page_open() is True


@when('the user uploads the test file')
def step_upload_test_file(context):
    file_path = _get_file_for_upload(context.test_config)
    context.uploaded_file_name = file_path.name  # saved for the check on the next page

    file_upload_page: FileUploadPage = context.page_factory.get_loaded_page(FileUploadPage)
    file_upload_page.upload_file(str(file_path))
    file_upload_page.click_upload_button()
