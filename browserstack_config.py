from selenium import webdriver

class BrowserStackConfig:
    USERNAME = "aliyaseitova_YzQFty"
    ACCESS_KEY = "Rv7vXWpxuxHy8dzqz6jU"
    HUB_URL = f"https://{USERNAME}:{ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub"
    
    @classmethod
    def get_chrome_driver(cls):
        print("=== Initializing Chrome on Windows 11 ===")
        
        options = webdriver.ChromeOptions()
        options.set_capability('browserName', 'Chrome')
        options.set_capability('browserVersion', 'latest')
        options.set_capability('bstack:options', {
            'os': 'Windows',
            'osVersion': '11',
            'projectName': 'Flight Booking Automation',
            'buildName': 'Excel Data Driven Test',
            'sessionName': 'Chrome Windows 11',
        })
        
        driver = webdriver.Remote(
            command_executor=cls.HUB_URL,
            options=options
        )
        
        print("✓ Chrome driver ready")
        return driver
    
    @classmethod
    def get_safari_driver(cls):
        print("=== Initializing Safari on macOS Sonoma ===")
        
        options = webdriver.SafariOptions()
        options.set_capability('browserName', 'Safari')
        options.set_capability('browserVersion', '17')
        options.set_capability('bstack:options', {
            'os': 'OS X',
            'osVersion': 'Sonoma',
            'projectName': 'Flight Booking Automation',
            'buildName': 'Excel Data Driven Test',
            'sessionName': 'Safari macOS Sonoma',
        })
        
        driver = webdriver.Remote(
            command_executor=cls.HUB_URL,
            options=options
        )
        
        print("✓ Safari driver ready")
        return driver
    
    @classmethod
    def get_firefox_driver(cls):
        print("=== Initializing Firefox on Windows 11 ===")
        
        options = webdriver.FirefoxOptions()
        options.set_capability('browserName', 'Firefox')
        options.set_capability('browserVersion', 'latest')
        options.set_capability('bstack:options', {
            'os': 'Windows',
            'osVersion': '11',
            'projectName': 'Flight Booking Automation',
            'buildName': 'Excel Data Driven Test',
            'sessionName': 'Firefox Windows 11',
        })
        
        driver = webdriver.Remote(
            command_executor=cls.HUB_URL,
            options=options
        )
        
        print("✓ Firefox driver ready")
        return driver