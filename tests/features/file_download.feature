
Feature: File Download
  As a user, I want to download a file
  So that I can keep a local copy of it

  @fixture.cleanup_download_dir
  Scenario: Download a file
    Given the main page is open
    When the user clicks on the "File Download" option
    Then the "File Download" page is open
    When the user downloads the test file
    Then the test file exists in the download folder