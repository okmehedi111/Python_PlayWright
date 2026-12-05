
Feature: File Upload
  As a user, I want to upload a file

  Scenario: Upload a file and verify its name
    Given the main page is open
    When the user navigates to the "File Upload" page
    Then the 'File Upload' page is open
    When the user uploads the test file
    Then the 'File Uploaded' page is open
      And the uploaded file name matches the test file