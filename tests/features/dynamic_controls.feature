
Feature: Dynamic Controls
  As a user, I want to enable a disabled input field and type into it

  Scenario: Enable the input field and enter text
    Given the main page is open
    When the user navigates to the "Dynamic Controls" page
    Then the 'Dynamic Controls' page is open
    When the user enables the input field
      And the user enters a random text in the input field
    Then the input field contains the entered text