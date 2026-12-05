Feature: Main page
  As a user, I want the main page to load correctly

  Scenario: Main page is loaded in a maximized window
    Given the browser window is maximized
      And the main page is open
    Then the page title is "The Internet"
      And the main heading contains "Welcome to the-internet"
      And the list of example links is not empty
