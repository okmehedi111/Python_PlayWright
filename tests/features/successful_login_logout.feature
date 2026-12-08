Feature: Form Authentication
  As a user, I want to log in and out of the secure area
  So that my access to protected content is secured by my credentials

  @successful_login_logout
  Scenario: Successful login and logout
    Given the main page is open
    When the user clicks on the "Form Authentication" option
      And the user logs in with valid credentials
    Then the login success message is displayed
    When the user logs out
    Then the "Form Authentication" page is open
