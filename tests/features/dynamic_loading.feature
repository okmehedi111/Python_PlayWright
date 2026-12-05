Feature: Dynamic Loading
  As a user, I want to wait for a hidden element to be rendered

  Scenario: Hidden element is loaded after clicking Start
    When the user opens the "/dynamic_loading/1" page
      And the user starts loading
    Then the loading indicator appears and then disappears
      And the dynamically loaded text is "Hello World!"
