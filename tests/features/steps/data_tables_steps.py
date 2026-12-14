from behave import when, then

from framework.utils import string_utils
from pages.data_tables_page import DataTablesPage


@when('the user sorts table 1 by the "{column_name}" column')
def step_sort_table(context, column_name):
    context.page_factory.get_loaded_page(DataTablesPage).sort_by_column(column_name)


@then('the row with {column_name} "{value}" in table 1 has the following values')
def step_verify_row_values(context, column_name, value):
    actual_row = context.page_factory.get_loaded_page(DataTablesPage).get_row(column_name, value)
    assert actual_row is not None, f"No row with {column_name} '{value}' was found in table 1"
    table_row = context.table[0]
    expected_values = dict(zip(table_row.headings, table_row.cells))
    actual_values = {column: actual_row[column] for column in expected_values}
    assert actual_values == expected_values, f"Expected row values: {expected_values}, Actual: {actual_values}"


@then('the "{column_name}" column of table 1 contains "{expected_values}" in this order')
def step_verify_column_order(context, column_name, expected_values):
    expected_list = string_utils.parse_list(expected_values)
    actual_list = context.page_factory.get_loaded_page(DataTablesPage).get_column_values(column_name)
    assert actual_list == expected_list, f"Expected {column_name} order: {expected_list}, Actual: {actual_list}"
