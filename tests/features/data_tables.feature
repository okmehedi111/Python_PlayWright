
Feature: Sortable Data Tables
  As a user, I want to see correct totals in the data tables

  Scenario: Total due amount in table 1
    Given the main page is open
    When the user navigates to the "Sortable Data Tables" page
    Then the 'Data Tables' page is open
      And the total due amount in table 1 is "251.00"
