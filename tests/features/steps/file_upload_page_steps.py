from behave import when, then

from pages.file_upload_page import FileUploadPage
from tests.features.fixtures import get_file_for_upload


@then("the 'File Upload' page is open")
def step_file_upload_page_is_open(context):
    file_upload_page: FileUploadPage = context.page_factory.get_page(FileUploadPage)
    file_upload_page.wait_for_page_to_load()
    assert file_upload_page.is_page_open() is True


@when('the user uploads the test file')
def step_upload_test_file(context):
    # Reads file_for_upload + source_dir from configuration.json
    # and raises FileNotFoundError if the file doesn't exist
    file_path = get_file_for_upload(context.test_config)
    context.uploaded_file_name = file_path.name  # saved for the check on the next page

    file_upload_page: FileUploadPage = context.page_factory.get_page(FileUploadPage)
    file_upload_page.upload_file(str(file_path))
    file_upload_page.click_upload_button()