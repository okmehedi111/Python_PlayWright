from playwright.sync_api import Page

from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class DataTablesPage(BasePage):

    def __init__(self, page: Page):
        unique_element = Label(
            page,
            page.get_by_role("heading", name="Data Tables"),
            "Data Tables Page Header"
        )

        super().__init__(page, unique_element, "Data Tables Page")

        self._due_cells = Label(
            page,
            page.locator("#table1 tbody td:nth-child(4)"),
            "Due Column Cells"
        )

    def get_due_values(self) -> list[str]:
        values = []

        rows_count = self._due_cells.count()

        for i in range(rows_count):
            value = self._due_cells.locator.nth(i).inner_text()
            values.append(value)

        return values