Feature: Hovers
  As a user, I want to see additional information when hovering over an avatar

  Scenario: Caption appears when hovering over the first avatar
    When the user opens the "/hovers" page
    Then the caption for avatar 1 is not displayed
    When the user hovers over avatar 1
    Then the caption for avatar 1 is displayed with the text "name: user1" and the link "View profile"
