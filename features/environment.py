def before_all(context):
    print("\\n=== Starting BDD Test Suite ===")
    context.excel_path = "FlightTestData.xlsx"
    context.sheet_name = "TestData"

def before_feature(context, feature):
    print(f"\\n--- Starting Feature: {feature.name} ---")

def before_scenario(context, scenario):
    print(f"\\n▶ Scenario: {scenario.name}")

def after_scenario(context, scenario):
    if scenario.status == 'passed':
        print(f"✓ Scenario PASSED: {scenario.name}")
    else:
        print(f"✗ Scenario FAILED: {scenario.name}")

def after_all(context):
    print("\\n=== BDD Test Suite Completed ===")
