
Feature: Basic Authentication
  As a user, I want to access a page protected by basic authentication
  So that I can view content reserved for authorized users

  Scenario: Access the Basic Auth page with valid credentials
    Given the main page is open
      And the user has valid basic auth credentials
    When the user clicks on the "Basic Auth" option
    Then the "Basic Auth" page is open
      And the Basic Auth success message is "Congratulations! You must have the proper credentials."