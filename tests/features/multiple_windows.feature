Feature: Multiple Windows
  As a user, I want to work with several browser tabs

  Scenario: Open a new tab, close it and return to the original tab
    When the user opens the "/windows" page
      And the user opens a new tab
    Then the number of open tabs is 2
      And the new tab heading is "New Window"
    When the user closes the new tab and returns to the original tab
    Then the number of open tabs is 1
      And the original tab heading is "Opening a new window"
