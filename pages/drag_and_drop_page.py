from typing import List

from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.elements_list import ElementsList
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

BLOCKS_LOCATOR = ".column"
HEADING_TEXT = "Drag and Drop"


class DragAndDropPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name=HEADING_TEXT), "Drag and Drop Page Header")
        super().__init__(page, unique_element, "Drag and Drop Page")
        self._blocks = ElementsList(page, BLOCKS_LOCATOR, "Blocks", Label)

    def _get_block(self, block_name: str) -> Label:
        block = next((block for block in self._blocks.get_list_of_elements() if block.get_text() == block_name), None)
        if block is None:
            raise ValueError(f"Block '{block_name}' was not found on the page")
        return block

    @step("Drag block '{source_name}' onto block '{target_name}'")
    def drag_block_onto_block(self, source_name: str, target_name: str) -> None:
        self._get_block(source_name).drag_and_drop_to_element(self._get_block(target_name))

    def get_blocks_order(self) -> List[str]:
        return [block.get_text() for block in self._blocks.get_list_of_elements()]
