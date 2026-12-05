Feature: Form Authentication
  As a user, I want to log in and out of the secure area

  @successful_login_logout
  Scenario: Successful login and logout
    Given the main page is open
    When the user navigates to the "Form Authentication" page
      And the user logs in with valid credentials
    Then the success message is displayed
    When the user logs out
    Then the 'Form Authentication' page is open
