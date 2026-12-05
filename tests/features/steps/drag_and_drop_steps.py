from behave import when, then

from framework.utils import string_utils
from pages.drag_and_drop_page import DragAndDropPage


@when('the user drags block "{source_name}" onto block "{target_name}"')
def step_drag_block(context, source_name, target_name):
    context.page_factory.get_loaded_page(DragAndDropPage).drag_block_onto_block(source_name, target_name)


@then('the blocks are in the order "{expected_order}"')
def step_verify_blocks_order(context, expected_order):
    expected_blocks = string_utils.parse_list(expected_order)
    actual_blocks = context.page_factory.get_loaded_page(DragAndDropPage).get_blocks_order()
    assert actual_blocks == expected_blocks, f"Expected blocks order: {expected_blocks}, Actual: {actual_blocks}"
