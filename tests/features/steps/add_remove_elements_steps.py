from behave import when, then

from pages.add_remove_elements_page import AddRemoveElementsPage


def _get_add_remove_page(context) -> AddRemoveElementsPage:
    add_remove_page: AddRemoveElementsPage = context.page_factory.get_page(AddRemoveElementsPage)
    add_remove_page.wait_for_page_to_load()
    return add_remove_page


@when("the user adds {count:d} elements")
def step_add_elements(context, count):
    _get_add_remove_page(context).add_elements(count)


@when("the user deletes {count:d} elements")
def step_delete_elements(context, count):
    _get_add_remove_page(context).delete_elements(count)


@then("there are {expected_count:d} Delete buttons")
def step_verify_delete_buttons_count(context, expected_count):
    actual_count = _get_add_remove_page(context).get_delete_buttons_count()
    assert actual_count == expected_count, f"Expected {expected_count} Delete buttons, Actual: {actual_count}"
