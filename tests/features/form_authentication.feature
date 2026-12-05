Feature: Form Authentication
  As a user, I want to log in to and log out of the secure area

  Scenario: Failed login, successful login and logout
    Given the main page is open
    When the user navigates to the "Form Authentication" page
      And the user logs in with the invalid password "wrong123"
    Then the current URL path is "/login"
      And the error message containing "Your password is invalid!" is displayed
    When the user clears the login fields
      And the user logs in with valid credentials
    Then the current URL path is "/secure"
      And the success message containing "You logged into a secure area!" is displayed
      And the logout button is visible
    When the user logs out
    Then the current URL path is "/login"
      And the success message containing "You logged out of the secure area!" is displayed
