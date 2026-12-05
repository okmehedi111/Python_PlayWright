
Feature: Nested Frames
  As a user, I want to read the content of nested frames

  Scenario: Check the text in the left and right frames
    Given the main page is open
    When the user navigates to the "Frames" page
      And the user navigates to the "Nested Frames" page
    Then the 'Nested Frames' page is open
      And the left frame contains the text "LEFT"
      And the right frame contains the text "RIGHT"