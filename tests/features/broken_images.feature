Feature: Broken Images
  As a user, I want to find the images that failed to load

  Scenario: Find broken images and take a screenshot
    When the user opens the "/broken_images" page
    Then the page has 3 images, 2 of them broken and 1 valid
    When the user takes a screenshot named "broken_images"
    Then the screenshot is saved to a file
