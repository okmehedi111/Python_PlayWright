from typing import List, Dict, Optional

from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.label import Label
from framework.ui.elements.table import Table
from framework.ui.pages.base_page import BasePage

HEADING_LOCATOR = 'h3:has-text("Data Tables")'
TABLE_1_LOCATOR = "table#table1"


class DataTablesPage(BasePage):

    def __init__(self, page: Page):
        header_locator = Label(page, page.locator(HEADING_LOCATOR), "Data Tables Page Header")
        super().__init__(page, header_locator, "Data Tables Page")

        self._table_1 = Table(page, TABLE_1_LOCATOR, "Table 1")

    @step("Wait for Table #1 to be visible and parse its content")
    def get_table1_content(self) -> List[Dict[str, str]]:
        self._table_1.state.wait_for_displayed()
        return self._table_1.parse_table_content()

    @step("Sort table 1 by the '{column_name}' column")
    def sort_by_column(self, column_name: str) -> None:
        header_cells = self._table_1.get_table_header_row().get_row_cells()
        header_cell = next((cell for cell in header_cells if cell.get_text() == column_name), None)
        if header_cell is None:
            raise ValueError(f"Column '{column_name}' was not found in table 1")
        header_cell.click()

    def get_row(self, column_name: str, value: str) -> Optional[Dict[str, str]]:
        """Returns the first row of table 1 whose column has the given value, or None."""
        return next((row for row in self.get_table1_content() if row[column_name] == value), None)

    def get_column_values(self, column_name: str) -> List[str]:
        return [row[column_name] for row in self.get_table1_content()]
