@smoke @regression
Feature: Excel Data Reading for Flight Booking
  As a QA engineer
  I want to read test data from Excel file
  So that I can use it for data-driven testing without hardcoded values

  Background:
    Given the Excel file "FlightTestData.xlsx" exists
    And the sheet "TestData" is available

  @smoke @task1
  Scenario: Successfully read flight test data from Excel
    Given I have an Excel file with flight booking data
    When I read data from sheet "TestData"
    Then I should get 3 test cases
    And each test case should have "Origin" field
    And each test case should have "Destination" field
    And each test case should have "DepartureDate" field
    And each test case should have "PassengerName" field
    And each test case should have "Email" field

  @regression @task1
  Scenario: Validate specific test data from Excel
    Given I have loaded test data from Excel
    When I access the first test case
    Then the "Origin" should be "New York"
    And the "Destination" should be "London"
    And the "PassengerName" should be "John Smith"
    And the "Email" should contain "@email.com"

