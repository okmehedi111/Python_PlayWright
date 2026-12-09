Feature: UI Test Automation login
  As a user, I want to login to the Sample App
  So that I can see the Welcome message

  Scenario: Log In with random Username
    Given UI Test Automation Playground page is open
    When the user click on "Sample App" link
    Then the "Sample App" page is opens
    When the user enter a random user name
      And the user enter password "pwd"
      And the user click on "Log In" button
    Then the Welcome message with the user name is displayed
