Feature: Checkboxes
  As a user, I want to toggle checkboxes

  Scenario: Toggle both checkboxes
    When the user opens the "/checkboxes" page
    Then checkbox 1 is unchecked
      And checkbox 2 is checked
    When the user clicks all checkboxes
    Then checkbox 1 is checked
      And checkbox 2 is unchecked
