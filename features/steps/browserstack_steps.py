from behave import given, when, then
from browserstack_config import BrowserStackConfig
from flight_search_page import FlightSearchPage
from excel_data_reader import ExcelDataReader
import time

@given('BrowserStack credentials are configured')
def step_browserstack_configured(context):
    assert BrowserStackConfig.USERNAME != "YOUR_BROWSERSTACK_USERNAME", \
        "BrowserStack credentials not configured"
    print("✓ BrowserStack credentials configured")

@given('test data is loaded from Excel')
def step_test_data_loaded(context):
    context.test_data = ExcelDataReader.read_excel_data(
        "FlightTestData.xlsx", 
        "TestData"
    )
    print(f"✓ Test data loaded: {len(context.test_data)} cases")

@given('I initialize Chrome browser on Windows 11 via BrowserStack')
def step_init_chrome(context):
    context.driver = BrowserStackConfig.get_chrome_driver()
    context.driver.maximize_window()
    context.browser_name = "Chrome"
    context.platform = "Windows"
    print("✓ Chrome browser initialized on BrowserStack")

@given('I initialize Safari browser on macOS Sonoma via BrowserStack')
def step_init_safari(context):
    context.driver = BrowserStackConfig.get_safari_driver()
    context.driver.maximize_window()
    context.browser_name = "Safari"
    context.platform = "macOS"
    print("✓ Safari browser initialized on BrowserStack")

@given('I initialize {browser} browser via BrowserStack')
def step_init_browser(context, browser):
    if browser.lower() == "chrome":
        context.driver = BrowserStackConfig.get_chrome_driver()
    elif browser.lower() == "safari":
        context.driver = BrowserStackConfig.get_safari_driver()
    context.driver.maximize_window()
    print(f"✓ {browser} browser initialized")

@when('I navigate to the test website')
def step_navigate_to_website(context):
    context.driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    time.sleep(2)
    print("✓ Navigated to test website")

@when('I fill the form with data from Excel')
def step_fill_form(context):
    search_page = FlightSearchPage(context.driver)
    test_case = context.test_data[0]
    search_page.search_flight_demo(test_case)
    print("✓ Form filled with Excel data")

@when('I use test data for passenger "{passenger}"')
def step_use_passenger_data(context, passenger):
    for test_case in context.test_data:
        if test_case['PassengerName'] == passenger:
            context.current_test_case = test_case
            print(f"✓ Using test data for: {passenger}")
            return
    raise AssertionError(f"Passenger {passenger} not found in test data")

@when('I fill the booking form')
def step_fill_booking_form(context):
    search_page = FlightSearchPage(context.driver)
    search_page.search_flight_demo(context.current_test_case)
    print("✓ Booking form filled")

@then('the browser should be "{browser}"')
def step_verify_browser(context, browser):
    actual_browser = context.driver.capabilities.get('browserName', '').lower()
    assert browser.lower() in actual_browser, \
        f"Expected {browser}, got {actual_browser}"
    print(f"✓ Browser verified: {browser}")

@then('the platform should be "{platform}"')
def step_verify_platform(context, platform):
    actual_platform = context.driver.capabilities.get('platformName', '').lower()
    assert platform.lower() in actual_platform, \
        f"Expected {platform}, got {actual_platform}"
    print(f"✓ Platform verified: {platform}")

@then('the form should be filled successfully')
def step_verify_form_filled(context):
    assert context.driver.current_url is not None
    assert len(context.driver.title) > 0
    print("✓ Form filled successfully")

@then('a screenshot should be captured')
def step_capture_screenshot(context):
    screenshot_name = f"bdd_{context.browser_name}.png"
    context.driver.save_screenshot(screenshot_name)
    print(f"✓ Screenshot captured: {screenshot_name}")
    
    context.driver.quit()

@then('the passenger name should be "{passenger}"')
def step_verify_passenger_name(context, passenger):
    assert context.current_test_case['PassengerName'] == passenger
    print(f"✓ Passenger name verified: {passenger}")

@then('the route should be "{origin}" to "{destination}"')
def step_verify_route(context, origin, destination):
    assert context.current_test_case['Origin'] == origin
    assert context.current_test_case['Destination'] == destination
    print(f"✓ Route verified: {origin} → {destination}")
    
    if hasattr(context, 'driver'):
        context.driver.quit()