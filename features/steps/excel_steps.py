from behave import given, when, then
from excel_data_reader import ExcelDataReader
import os

@given('the Excel file "{filename}" exists')
def step_excel_file_exists(context, filename):
    context.excel_file = filename
    assert os.path.exists(filename), f"Excel file {filename} not found"
    print(f"✓ Excel file exists: {filename}")

@given('the sheet "{sheet_name}" is available')
def step_sheet_available(context, sheet_name):
    context.sheet_name = sheet_name
    print(f"✓ Sheet name set: {sheet_name}")

@given('I have an Excel file with flight booking data')
def step_have_excel_file(context):
    context.excel_path = "FlightTestData.xlsx"
    assert os.path.exists(context.excel_path), "Excel file not found"
    print(f"✓ Excel file ready: {context.excel_path}")

@when('I read data from sheet "{sheet_name}"')
def step_read_data_from_sheet(context, sheet_name):
    context.test_data = ExcelDataReader.read_excel_data(
        context.excel_path, 
        sheet_name
    )
    print(f"✓ Read {len(context.test_data)} test cases from Excel")

@then('I should get {count:d} test cases')
def step_verify_test_case_count(context, count):
    assert len(context.test_data) == count, \
        f"Expected {count} test cases, got {len(context.test_data)}"
    print(f"✓ Verified: {count} test cases loaded")

@then('each test case should have "{field}" field')
def step_verify_field_exists(context, field):
    for i, test_case in enumerate(context.test_data):
        assert field in test_case, \
            f"Test case {i+1} missing field: {field}"
    print(f"✓ All test cases have '{field}' field")

@given('I have loaded test data from Excel')
def step_load_test_data(context):
    context.test_data = ExcelDataReader.read_excel_data(
        "FlightTestData.xlsx", 
        "TestData"
    )
    print(f"✓ Loaded {len(context.test_data)} test cases")

@when('I access the first test case')
def step_access_first_test_case(context):
    context.current_test_case = context.test_data[0]
    print(f"✓ Accessed first test case: {context.current_test_case}")

@then('the "{field}" should be "{value}"')
def step_verify_field_value(context, field, value):
    actual_value = context.current_test_case.get(field, "").split()[0]  # Handle dates
    assert actual_value == value, \
        f"Expected {field}='{value}', got '{actual_value}'"
    print(f"✓ Verified: {field} = {value}")

@then('the "{field}" should contain "{substring}"')
def step_verify_field_contains(context, field, substring):
    actual_value = context.current_test_case.get(field, "")
    assert substring in actual_value, \
        f"{field} should contain '{substring}', got '{actual_value}'"
    print(f"✓ Verified: {field} contains {substring}")
