Feature: Key Presses
  As a user, I want to see which keys I pressed

  Scenario: Press ESCAPE and TAB in the input field
    When the user opens the "/key_presses" page
      And the user focuses the input field
      And the user presses the ESCAPE key
    Then the key press result is "You entered: ESCAPE"
    When the user presses the TAB key
    Then the key press result is "You entered: TAB"
