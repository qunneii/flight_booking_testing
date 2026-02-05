@smoke @regression
Feature: Cross-Browser Testing on BrowserStack
  As a QA engineer
  I want to run tests on multiple browsers using BrowserStack
  So that I can ensure cross-browser compatibility

  Background:
    Given BrowserStack credentials are configured
    And test data is loaded from Excel

  @smoke @task2 @chrome
  Scenario: Run flight search test on Chrome Windows 11
    Given I initialize Chrome browser on Windows 11 via BrowserStack
    When I navigate to the test website
    And I fill the form with data from Excel
    Then the browser should be "Chrome"
    And the platform should be "Windows"
    And the form should be filled successfully
    And a screenshot should be captured

  @smoke @task2 @safari
  Scenario: Run flight search test on Safari macOS
    Given I initialize Safari browser on macOS Sonoma via BrowserStack
    When I navigate to the test website
    And I fill the form with data from Excel
    Then the browser should be "Safari"
    And the platform should be "macOS"
    And the form should be filled successfully
    And a screenshot should be captured

  @regression @task2
  Scenario Outline: Test with multiple passengers from Excel
    Given I initialize <browser> browser via BrowserStack
    When I use test data for passenger "<passenger>"
    And I fill the booking form
    Then the passenger name should be "<passenger>"
    And the route should be "<origin>" to "<destination>"

    Examples:
      | browser | passenger    | origin      | destination |
      | Chrome  | John Smith   | New York    | London      |
      | Safari  | Jane Doe     | Los Angeles | Tokyo       |
      | Chrome  | Bob Johnson  | Chicago     | Paris       |
