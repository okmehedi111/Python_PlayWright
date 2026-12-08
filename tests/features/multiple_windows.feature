
Feature: Multiple Windows
  As a user, I want to open a link in a new window
  So that I can view related content without leaving the current page

  Scenario: New window text is displayed
    Given the main page is open
    When the user clicks on the "Multiple Windows" option
    Then the "Multiple Windows" page is open
    When the user clicks on the "Click Here" link to open a new window
    Then the "New Window" page is open
      And the new window displays the text "New Window"