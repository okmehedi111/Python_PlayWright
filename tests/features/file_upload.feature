
Feature: File Upload
  As a user, I want to upload a file
  So that the application receives and confirms my file

  Scenario: Upload a file and verify its name
    Given the main page is open
    When the user clicks on the "File Upload" option
    Then the "File Upload" page is open
    When the user uploads the test file
    Then the "File Uploaded" page is open
      And the uploaded file name matches the test file