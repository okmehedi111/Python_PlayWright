
Feature: Dynamic Controls
  As a user, I want to enable a disabled input field and type into it
  So that I can enter data once the field becomes available

  Scenario: Enable the input field and enter text
    Given the main page is open
    When the user clicks on the "Dynamic Controls" option
    Then the "Dynamic Controls" page is open
    When the user enables the input field
      And the user enters random text in the input field
    Then the input field contains the entered text