
Feature: Basic Authentication
  As a user, I want to access a page protected by basic authentication

  Scenario: Access the Basic Auth page with valid credentials
    Given the main page is open
      And the browser is configured with valid basic auth credentials
    When the user navigates to the "Basic Auth" page
    Then the 'Basic Auth' page is open
      And the success message is "Congratulations! You must have the proper credentials."