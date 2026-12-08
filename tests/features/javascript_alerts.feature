
Feature: JavaScript Alerts
  As a user, I want to handle JavaScript alerts
  So that the page responds correctly to my choice in each dialog

  Scenario: Accept a JS alert
    Given the main page is open
    When the user clicks on the "JavaScript Alerts" option
      And the user clicks on the JS Alert button and accepts the dialog
    Then the result message is "You successfully clicked an alert"

  Scenario: Dismiss a JS confirm dialog
    Given the main page is open
    When the user clicks on the "JavaScript Alerts" option
      And the user clicks on the JS Confirm button and dismisses the dialog
    Then the result message is "You clicked: Cancel"


  Scenario Outline: Enter text into a JS prompt dialog
    Given the main page is open
    When the user clicks on the "JavaScript Alerts" option
      And the user clicks on the JS Prompt button and enters "<input_text>"
    Then the result message is "You entered: <input_text>"
    Examples:
      | input_text |
      | hello      |