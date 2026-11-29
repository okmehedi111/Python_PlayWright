from decimal import Decimal

import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage
from pages.data_tables_page import DataTablesPage


EXPECTED_DUE_VALUE = Decimal("251.00")
CURRENCY_SYMBOL = "$"


@pytest.mark.data_tables
class TestDataTables:

    def test_data_table(self, browser: Browser):

        # Step 1: Open website
        browser.open_url(TEST_APP_URL)

        # Step 2: Verify Main Page
        main_page = MainPage(browser.page)
        main_page.wait_for_page_to_load()
        assert main_page.is_page_open() is True

        # Step 3: Navigate to Sortable Data Tables
        main_page.click_navigation_link("Sortable Data Tables")

        # Step 4: Verify Data Tables Page
        data_tables_page = DataTablesPage(browser.page)
        data_tables_page.wait_for_page_to_load()
        assert data_tables_page.is_page_open() is True

        # Step 5: Get all Due values
        due_values = data_tables_page.get_due_values()

        # Step 6: Calculate the total
        total_sum = Decimal("0.00")

        for value in due_values:
            clean_value = value.replace(CURRENCY_SYMBOL, "").strip()
            total_sum += Decimal(clean_value)

        # Step 7: Verify the total
        assert total_sum == EXPECTED_DUE_VALUE, (
            f"Expected Due amount: {EXPECTED_DUE_VALUE}, "
            f"Actual: {total_sum}"
        )
