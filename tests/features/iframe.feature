
Feature: iFrame
  As a user, I want to type text into an editor embedded in an iFrame

  Scenario: Enter text in the iFrame editor
    Given the main page is open
    When the user navigates to the "Frames" page
      And the user navigates to the "iFrame" page
    Then the 'iFrame' page is open
    When the user enters "test" in the iFrame editor
    Then the iFrame editor contains "test"