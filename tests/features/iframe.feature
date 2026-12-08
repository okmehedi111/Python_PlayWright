
Feature: iFrame
  As a user, I want to type text into an editor embedded in an iFrame
  So that I can edit content inside embedded pages

  Scenario: Enter text in the iFrame editor
    Given the main page is open
    When the user clicks on the "Frames" option
      And the user clicks on the "iFrame" option
    Then the "iFrame" page is open
    When the user enters "test" in the iFrame editor
    Then the iFrame editor contains "test"