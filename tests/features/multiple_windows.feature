
Feature: Multiple Windows
  As a user, I want to open a link in a new window

  Scenario: New window text is displayed
    Given the main page is open
    When the user navigates to the "Multiple Windows" page
    Then the 'Multiple Windows' page is open
    When the user opens a new window
    Then the 'New Window' page is open
      And the new window displays the text "New Window"