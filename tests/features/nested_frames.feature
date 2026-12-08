
Feature: Nested Frames
  As a user, I want to read the content of nested frames
  So that I can verify that each frame shows the correct text

  Scenario: Check the text in the left and right frames
    Given the main page is open
    When the user clicks on the "Frames" option
      And the user clicks on the "Nested Frames" option
    Then the "Nested Frames" page is open
      And the left frame contains the text "LEFT"
      And the right frame contains the text "RIGHT"