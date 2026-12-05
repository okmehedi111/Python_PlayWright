from behave import when, then

from pages.hovers_page import HoversPage


@when("the user hovers over avatar {number:d}")
def step_hover_avatar(context, number):
    context.page_factory.get_loaded_page(HoversPage).hover_avatar(number)


@then("the caption for avatar {number:d} is not displayed")
def step_verify_caption_hidden(context, number):
    assert not context.page_factory.get_loaded_page(HoversPage).is_caption_displayed(number), \
        f"Caption for avatar {number} is displayed without hovering"


@then('the caption for avatar {number:d} is displayed with the text "{expected_text}" and the link "{expected_link}"')
def step_verify_caption_displayed(context, number, expected_text, expected_link):
    hovers_page = context.page_factory.get_loaded_page(HoversPage)
    assert hovers_page.is_caption_displayed(number), f"Caption for avatar {number} is not displayed after hovering"
    actual_text = hovers_page.get_caption_text(number)
    actual_link = hovers_page.get_profile_link_text(number)
    assert actual_text == expected_text, f"Expected caption: '{expected_text}', Actual: '{actual_text}'"
    assert actual_link == expected_link, f"Expected link: '{expected_link}', Actual: '{actual_link}'"
