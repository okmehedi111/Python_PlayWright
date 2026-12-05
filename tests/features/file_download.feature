
Feature: File Download
  As a user, I want to download a file

  @fixture.cleanup_download_dir
  Scenario: Download a file
    Given the main page is open
    When the user navigates to the "File Download" page
    Then the 'File Download' page is open
    When the user downloads the test file
    Then the test file exists in the download folder