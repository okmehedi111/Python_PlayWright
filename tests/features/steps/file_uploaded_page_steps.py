from behave import then

from pages.uploaded_file_page import UploadedFilePage


@then('the "File Uploaded" page is open')
def step_file_uploaded_page_is_open(context):
    uploaded_file_page: UploadedFilePage = context.page_factory.get_page(UploadedFilePage)
    uploaded_file_page.wait_for_page_to_load()
    assert uploaded_file_page.is_page_open() is True


@then('the uploaded file name matches the test file')
def step_verify_uploaded_file_name(context):
    uploaded_file_page: UploadedFilePage = context.page_factory.get_page(UploadedFilePage)
    actual_file_name = uploaded_file_page.get_uploaded_file_name()
    assert actual_file_name == context.uploaded_file_name, (
        f"Expected file name: '{context.uploaded_file_name}', Actual: '{actual_file_name}'"
    )