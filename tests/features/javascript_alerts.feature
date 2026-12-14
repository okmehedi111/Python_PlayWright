Feature: JavaScript Alerts
  As a user, I want to handle JavaScript dialogs

  Scenario: Accept an alert, dismiss a confirm and submit a prompt
    When the user opens the "/javascript_alerts" page
      And the user clicks the JS Alert button and accepts the dialog
    Then the dialog message is "I am a JS Alert"
      And the result message is "You successfully clicked an alert"
    When the user clicks the JS Confirm button and dismisses the dialog
    Then the dialog message is "I am a JS Confirm"
      And the result message is "You clicked: Cancel"
    When the user clicks the JS Prompt button and enters "Selenium"
    Then the result message is "You entered: Selenium"
