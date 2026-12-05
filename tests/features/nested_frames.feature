Feature: Nested Frames
  As a user, I want to read the content of nested frames

  Scenario: Read the text of the middle and bottom frames
    When the user opens the "/nested_frames" page
    Then the middle frame contains the text "MIDDLE"
      And the bottom frame contains the text "BOTTOM"
