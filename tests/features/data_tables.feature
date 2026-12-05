Feature: Sortable Data Tables
  As a user, I want to find data in the tables and sort it

  Scenario: Total due amount in table 1
    Given the main page is open
    When the user navigates to the "Sortable Data Tables" page
    Then the 'Data Tables' page is open
      And the total due amount in table 1 is "251.00"

  Scenario: Find a row and sort table 1 by last name
    When the user opens the "/tables" page
    Then the row with Last Name "Conway" in table 1 has the following values
      | First Name | Email                 | Due    |
      | Tim        | tconway@earthlink.net | $50.00 |
    When the user sorts table 1 by the "Last Name" column
    Then the "Last Name" column of table 1 contains "Bach, Conway, Doe, Smith" in this order
