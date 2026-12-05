Feature: JavaScript Alerts
  As a user, I want to handle JavaScript dialogs

  Scenario: Accept a JS alert
    When the user opens the "/javascript_alerts" page
      And the user clicks the JS Alert button and accepts the dialog
    Then the dialog message is "I am a JS Alert"
      And the result message is "You successfully clicked an alert"

  Scenario: Dismiss a JS confirm dialog
    When the user opens the "/javascript_alerts" page
      And the user clicks the JS Confirm button and dismisses the dialog
    Then the dialog message is "I am a JS Confirm"
      And the result message is "You clicked: Cancel"

  Scenario: Enter text into a JS prompt dialog
    When the user opens the "/javascript_alerts" page
      And the user clicks the JS Prompt button and enters "Selenium"
    Then the result message is "You entered: Selenium"
