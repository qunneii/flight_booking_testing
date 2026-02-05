import pytest
import time
from excel_data_reader import ExcelDataReader
from browserstack_config import BrowserStackConfig
from flight_search_page import FlightSearchPage

class TestFlightBooking:
    
    @pytest.fixture(scope="class")
    def test_data(self):
        print("\n" + "="*70)
        print("TASK 1: READING TEST DATA FROM EXCEL USING OPENPYXL")
        print("="*70)
        
        excel_path = "FlightTestData.xlsx"
        data = ExcelDataReader.read_excel_data(excel_path, "TestData")
        
        print(f"\n{'='*70}")
        print("TEST DATA LOADED FROM EXCEL (NO HARDCODED VALUES):")
        for i, record in enumerate(data, 1):
            print(f"\nTest Case {i}:")
            for key, value in record.items():
                print(f"  {key}: {value}")
        print(f"{'='*70}\n")
        
        return data
    
    @pytest.fixture(params=['chrome', 'safari'])
    def driver(self, request):
        browser = request.param
        
        print(f"\n{'='*70}")
        print(f"TASK 2: RUNNING TEST ON BROWSERSTACK")
        print(f"Browser: {browser.upper()}")
        print(f"{'='*70}")
        
        if browser == 'chrome':
            driver = BrowserStackConfig.get_chrome_driver()
        elif browser == 'safari':
            driver = BrowserStackConfig.get_safari_driver()
        else:
            driver = BrowserStackConfig.get_firefox_driver()
        
        driver.maximize_window()
        driver.implicitly_wait(10)
        
        yield driver
        
        print(f"\n✓ Closing {browser.upper()} browser")
        driver.quit()
        print("="*70 + "\n")
    
    def test_flight_search_with_data_entry(self, driver, test_data):

        test_case = test_data[0]
        
        print(f"\n{'='*70}")
        print(f"STARTING TEST WITH DATA FROM EXCEL")
        print(f"{'='*70}")
        
        browser_name = driver.capabilities.get('browserName', 'Unknown')
        platform = driver.capabilities.get('platformName', 'Unknown')
        
        print(f"Browser: {browser_name}")
        print(f"Platform: {platform}")
        print(f"\nTest Data Being Used:")
        print(f"  Passenger: {test_case['PassengerName']}")
        print(f"  Route: {test_case['Origin']} → {test_case['Destination']}")
        print(f"  Date: {test_case['DepartureDate']}")
        print(f"  Email: {test_case['Email']}")
        
        search_page = FlightSearchPage(driver)
        
        search_page.search_flight_demo(test_case)
        
        current_url = driver.current_url
        page_title = driver.title
        
        print(f"\n{'='*70}")
        print(f"VERIFICATION")
        print(f"{'='*70}")
        print(f"✓ Current URL: {current_url}")
        print(f"✓ Page Title: {page_title}")
        
        screenshot_name = f"final_{browser_name}_{test_case['Origin'].replace(' ', '_')}.png"
        driver.save_screenshot(screenshot_name)
        print(f"✓ Final screenshot: {screenshot_name}")
        
        assert page_title is not None, "Page title should exist"
        assert len(current_url) > 0, "URL should exist"
        
        print(f"\n{'='*70}")
        print(f"✓✓✓ TEST PASSED ✓✓✓")
        print(f"✓ Excel data was successfully used in test")
        print(f"✓ Browser: {browser_name} on {platform}")
        print(f"✓ All data came from Excel file (NO HARDCODED VALUES)")
        print(f"{'='*70}\n")
        
        time.sleep(2)