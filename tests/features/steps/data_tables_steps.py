import math

from behave import then

from pages.data_tables_page import DataTablesPage

TOLERANCE = 0.01  # one cent


@then("the 'Data Tables' page is open")
def step_data_tables_page_is_open(context):
    data_tables_page: DataTablesPage = context.page_factory.get_page(DataTablesPage)
    data_tables_page.wait_for_page_to_load()
    assert data_tables_page.is_page_open() is True


@then('the total due amount in table 1 is "{expected_total:f}"')
def step_verify_total_due(context, expected_total):
    data_tables_page: DataTablesPage = context.page_factory.get_page(DataTablesPage)
    content = data_tables_page.get_table1_content()
    actual_total = data_tables_page.get_total_due_value(content)
    assert math.isclose(actual_total, expected_total, abs_tol=TOLERANCE), (
        f"Expected Due amount: {expected_total} (±{TOLERANCE}), Actual: {actual_total}"
    )