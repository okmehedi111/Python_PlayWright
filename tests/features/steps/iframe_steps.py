from behave import when, then

from pages.iframe_page import IframePage


@then("the 'iFrame' page is open")
def step_iframe_page_is_open(context):
    iframe_page: IframePage = context.page_factory.get_page(IframePage)
    iframe_page.wait_for_page_to_load()
    assert iframe_page.is_page_open() is True


@when('the user enters "{text}" in the iFrame editor')
def step_enter_text_in_iframe(context, text):
    iframe_page: IframePage = context.page_factory.get_page(IframePage)
    iframe_page.type_text_in_iframe(text)


@then('the iFrame editor contains "{text}"')
def step_verify_iframe_text(context, text):
    iframe_page: IframePage = context.page_factory.get_page(IframePage)
    actual_text = iframe_page.get_iframe_text()
    assert actual_text == text, f"Expected iFrame text: '{text}', Actual: '{actual_text}'"