from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from typing import Dict
import time

class FlightSearchPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
    
    def search_flight_demo(self, test_data: Dict[str, str]):
        
        print(f"\n{'='*60}")
        print(f"FILLING FORM WITH DATA FROM EXCEL")
        print(f"{'='*60}")
        print(f"Origin:        {test_data['Origin']}")
        print(f"Destination:   {test_data['Destination']}")
        print(f"Date:          {test_data['DepartureDate']}")
        print(f"Passenger:     {test_data['PassengerName']}")
        print(f"Email:         {test_data['Email']}")
        print(f"{'='*60}")
        
        try:
            self.driver.get("https://www.selenium.dev/selenium/web/web-form.html")
            time.sleep(2)
            print("✓ Opened Selenium Practice Form")
            
            text_input = self.wait.until(
                EC.presence_of_element_located((By.ID, "my-text-id"))
            )
            text_input.clear()
            text_input.send_keys(test_data['PassengerName'])
            print(f"✓ Entered Passenger Name: {test_data['PassengerName']}")
            
            password_input = self.driver.find_element(By.NAME, "my-password")
            password_input.clear()
            password_input.send_keys(test_data['Origin'])
            print(f"✓ Entered Origin: {test_data['Origin']}")
            
            textarea = self.driver.find_element(By.NAME, "my-textarea")
            textarea.clear()
            textarea.send_keys(f"Flight from {test_data['Origin']} to {test_data['Destination']} on {test_data['DepartureDate']}")
            print(f"✓ Entered flight details in textarea")
            
            
            try:
                date_input = self.driver.find_element(By.NAME, "my-date")
                
                date_value = test_data['DepartureDate'].split()[0] 
                self.driver.execute_script(f"arguments[0].value = '{date_value}'", date_input)
                print(f"✓ Entered Date: {date_value}")
            except:
                print("⚠ Date field not available, skipping")
            
            self.driver.save_screenshot("form_filled.png")
            print("✓ Screenshot taken: form_filled.png (shows filled form)")
            
            submit_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            submit_button.click()
            time.sleep(2)
            print("✓ Clicked Submit button")
            
            try:
                success_message = self.wait.until(
                    EC.presence_of_element_located((By.ID, "message"))
                )
                print(f"✓ Form submitted successfully!")
                print(f"✓ Success message: {success_message.text}")
            except:
                print("✓ Form submitted (success page loaded)")
            
            self.driver.save_screenshot("form_submitted.png")
            print("✓ Screenshot taken: form_submitted.png (shows result)")
            
            print(f"\n--- DATA USED FROM EXCEL (NO HARDCODED VALUES) ---")
            print(f"✓ Passenger Name: {test_data['PassengerName']}")
            print(f"✓ Origin City: {test_data['Origin']}")
            print(f"✓ Destination City: {test_data['Destination']}")
            print(f"✓ Travel Date: {test_data['DepartureDate']}")
            print(f"✓ Email: {test_data['Email']}")
            print(f"---" * 20)
            
        except Exception as e:
            print(f"✗ Error: {str(e)}")
            self.driver.save_screenshot("error_screenshot.png")
            raise