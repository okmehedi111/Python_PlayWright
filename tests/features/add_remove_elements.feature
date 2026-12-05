Feature: Add/Remove Elements
  As a user, I want to add and remove elements dynamically

  Scenario: Add five elements and delete two of them
    When the user opens the "/add_remove_elements/" page
      And the user adds 5 elements
    Then there are 5 Delete buttons
    When the user deletes 2 elements
    Then there are 3 Delete buttons
