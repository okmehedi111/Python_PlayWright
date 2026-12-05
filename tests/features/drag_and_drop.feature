Feature: Drag and Drop
  As a user, I want to swap blocks by dragging them

  Scenario: Drag block A onto block B
    When the user opens the "/drag_and_drop" page
      And the user drags block "A" onto block "B"
    Then the blocks are in the order "B, A"
