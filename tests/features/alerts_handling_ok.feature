
Feature: JavaScript Alerts
  As a user, I want to handle JavaScript alerts

  @fixture.register_dialog_handler
  Scenario: Accept a JS alert
    Given the main page is open
    When the user navigates to the "JavaScript Alerts" page
      And the user clicks the JS Alert button
    Then the result message is "You successfully clicked an alert"