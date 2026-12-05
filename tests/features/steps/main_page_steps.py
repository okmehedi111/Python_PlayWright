from behave import given, when, then

from pages.main_page import MainPage


@given("the main page is open")
def step_main_page_is_open(context):
    main_page: MainPage = context.page_factory.get_page(MainPage)
    main_page.wait_for_page_to_load()
    assert main_page.is_page_open() is True


@when('the user navigates to the "{link_name}" page')
def step_navigate_to_page(context, link_name):
    main_page: MainPage = context.page_factory.get_page(MainPage)
    main_page.click_navigation_link(link_name)


@then('the page title is "{expected_title}"')
def step_verify_page_title(context, expected_title):
    main_page: MainPage = context.page_factory.get_page(MainPage)
    actual_title = main_page.get_title()
    assert actual_title == expected_title, f"Expected page title: '{expected_title}', Actual: '{actual_title}'"


@then('the main heading contains "{expected_text}"')
def step_verify_main_heading(context, expected_text):
    main_page: MainPage = context.page_factory.get_page(MainPage)
    actual_text = main_page.get_heading_text()
    assert expected_text in actual_text, f"Expected heading to contain: '{expected_text}', Actual: '{actual_text}'"


@then("the list of example links is not empty")
def step_verify_links_not_empty(context):
    main_page: MainPage = context.page_factory.get_page(MainPage)
    assert main_page.get_example_links_count() > 0, "The list of example links is empty"
