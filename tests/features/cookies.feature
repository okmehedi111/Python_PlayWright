
Feature: Cookies
  As a user, I want to manage browser cookies
  So that my stored preferences can be added and removed

  Scenario: Add and clear a cookie
    Given the main page is open
    When the user adds a cookie "testKey" with the value "testValue"
    Then the cookie "testKey" has the value "testValue"
    When the user clears all cookies
    Then the cookie "testKey" does not exist