Feature: Dropdown
  As a user, I want to select an option from a dropdown list

  Scenario: Select an option in the dropdown
    When the user opens the "/dropdown" page
      And the user selects "Option 2" in the dropdown
    Then the selected dropdown option is "Option 2" with value "2"
      And the dropdown option "Please select an option" is disabled
