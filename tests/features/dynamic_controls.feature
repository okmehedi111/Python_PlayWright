Feature: Dynamic Controls
  As a user, I want to work with controls that appear and change dynamically

  Scenario: Remove the checkbox and enable the input field
    When the user opens the "/dynamic_controls" page
      And the user removes the checkbox
    Then the checkbox is removed
      And the message "It's gone!" is displayed
    When the user enables the input field
      And the user types "Selenium" in the input field
    Then the input field is enabled
      And the message "It's enabled!" is displayed
      And the input field value is "Selenium"
