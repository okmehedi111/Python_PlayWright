from behave import when, then

from pages.add_remove_elements_page import AddRemoveElementsPage


@when("the user adds {count:d} elements")
def step_add_elements(context, count):
    context.page_factory.get_loaded_page(AddRemoveElementsPage).add_elements(count)


@when("the user deletes {count:d} elements")
def step_delete_elements(context, count):
    context.page_factory.get_loaded_page(AddRemoveElementsPage).delete_elements(count)


@then("there are {expected_count:d} Delete buttons")
def step_verify_delete_buttons_count(context, expected_count):
    actual_count = context.page_factory.get_loaded_page(AddRemoveElementsPage).get_delete_buttons_count()
    assert actual_count == expected_count, f"Expected {expected_count} Delete buttons, Actual: {actual_count}"
