# Test Automation Framework

A comprehensive test automation framework featuring data-driven testing, cross-browser testing, API testing, and BDD implementation using Python and Selenium.

## Features

- ✅ **Data-Driven Testing** - Excel-based test data management with openpyxl
- ✅ **Cross-Browser Testing** - Cloud testing via BrowserStack (Chrome, Safari, Firefox)
- ✅ **API Testing** - RESTful API validation with comprehensive assertions
- ✅ **BDD Framework** - Human-readable test scenarios using Behave
- ✅ **Automatic Screenshots** - Screenshot capture on test execution
- ✅ **Page Object Pattern** - Maintainable and scalable architecture

## Tech Stack

- **Python 3.8+**
- **Selenium WebDriver** - Browser automation
- **Behave** - BDD framework with Gherkin syntax
- **pytest** - Testing framework
- **openpyxl** - Excel file operations
- **requests** - HTTP library for API testing
- **BrowserStack** - Cloud testing platform

## Project Structure

```
FlightBookingProject/
├── README.md
├── requirements.txt
├── FlightTestData.xlsx
│
├── Core Files
│   ├── excel_data_reader.py
│   ├── browserstack_config.py
│   ├── flight_search_page.py
│   └── test_flight_booking.py
│
├── API Testing
│   ├── api_tests.py
│   └── api_collection.json
│
└── features/                  (BDD)
    ├── excel_data_reading.feature
    ├── browserstack_testing.feature
    ├── environment.py
    └── steps/
        ├── __init__.py
        ├── excel_steps.py
        └── browserstack_steps.py
```

## Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher
- BrowserStack account (free trial available)

### 2. Clone Repository
```bash
git clone <repository-url>
cd FlightBookingProject
```

### 3. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure BrowserStack
Update credentials in `browserstack_config.py`:
```python
USERNAME = "your_browserstack_username"
ACCESS_KEY = "your_browserstack_access_key"
```

## Running Tests

### Pytest Tests
```bash
# Run all tests
pytest test_flight_booking.py -v -s

# Run specific browser
pytest test_flight_booking.py -v -s -k chrome
pytest test_flight_booking.py -v -s -k safari
```

### BDD Tests (Behave)
```bash
# Run all BDD scenarios
behave

# Run specific tags
behave --tags=@smoke
behave --tags=@regression
behave --tags=@task1
behave --tags=@chrome

# Run specific feature
behave features/excel_data_reading.feature
behave features/browserstack_testing.feature

# Generate HTML report
behave -f html -o bdd_report.html
```

### API Tests
```bash
# Python script
python api_tests.py

# Or import api_collection.json into Postman
```

## Test Cases

### Excel Data Reading
- ✅ Verify Excel file exists
- ✅ Read test data from sheet
- ✅ Validate all required fields
- ✅ Check data count and structure

### Cross-Browser Tests
- ✅ Chrome on Windows 11
- ✅ Safari on macOS Sonoma
- ✅ Firefox on Windows 11
- ✅ Form data entry from Excel
- ✅ Screenshot capture

### API Tests (JSONPlaceholder)
- ✅ GET /posts - Retrieve all posts
- ✅ GET /posts/1 - Retrieve single post
- ✅ POST /posts - Create new post
- ✅ PUT /posts/1 - Update entire post
- ✅ PATCH /posts/1 - Partial update
- ✅ DELETE /posts/1 - Delete post
- ✅ GET /users/1 - Retrieve user

### BDD Scenarios
- ✅ Excel data validation
- ✅ Multi-browser execution
- ✅ Data-driven test scenarios
- ✅ Scenario outlines with examples

## Test Reports

### Generated Artifacts

1. **Screenshots** - `*.png`
   - `form_filled.png` - Form with data entered
   - `form_submitted.png` - Submission result
   - `bdd_Chrome_Windows.png` - BDD Chrome test
   - `bdd_Safari_macOS.png` - BDD Safari test

2. **BDD HTML Report** - `bdd_report.html`
   ```bash
   behave -f html -o bdd_report.html
   ```

3. **Console Output**
   - Detailed step execution
   - Pass/fail status for each test
   - Data values used from Excel

## Configuration Files

### pytest.ini
```ini
[pytest]
markers =
    smoke: Quick smoke tests
    regression: Full regression suite
```

### requirements.txt
```
selenium==4.16.0
openpyxl==3.1.2
pytest==7.4.3
behave==1.2.6
requests==2.31.0
```

### Excel Test Data (FlightTestData.xlsx)
| Origin | Destination | DepartureDate | PassengerName | Email |
|--------|-------------|---------------|---------------|-------|
| New York | London | 2026-03-15 | John Smith | john.smith@email.com |
| Los Angeles | Tokyo | 2026-04-20 | Jane Doe | jane.doe@email.com |
| Chicago | Paris | 2026-05-10 | Bob Johnson | bob.j@gmail.com |

## BDD Tags

| Tag | Purpose |
|-----|---------|
| `@smoke` | Quick smoke tests |
| `@regression` | Full regression suite |
| `@task1` | Excel data reading tests |
| `@task2` | BrowserStack cross-browser tests |
| `@chrome` | Chrome-specific tests |
| `@safari` | Safari-specific tests |

## Framework Architecture

### Test Execution Flow
```
Test Start
    ↓
Load Excel Data (openpyxl)
    ↓
Initialize Browser (BrowserStack)
    ↓
Fill Form with Excel Data
    ↓
Validate Results
    ↓
Capture Screenshots
    ↓
Close Browser
    ↓
Generate Reports
```

### BDD Execution Flow
```
behave command
    ↓
Read .feature files
    ↓
Match steps to step definitions
    ↓
Execute Python code
    ↓
Report results (Pass/Fail)
```

## Adding New Tests

### Pytest Test
```python
import pytest

class TestNewFeature:
    
    def test_new_scenario(self, driver, test_data):
        """Test description"""
        # Your test code
        driver.get("https://example.com")
        assert driver.title is not None
```

### BDD Scenario
```gherkin
@smoke
Scenario: New test scenario
  Given precondition is met
  When action is performed
  Then expected result occurs
```

### Step Definition
```python
from behave import given, when, then

@given('precondition is met')
def step_impl(context):
    # Setup code
    pass

@when('action is performed')
def step_impl(context):
    # Action code
    pass

@then('expected result occurs')
def step_impl(context):
    # Validation code
    assert True
```

## Troubleshooting

### Issue: BrowserStack authentication fails
**Solution:** Verify USERNAME and ACCESS_KEY in `browserstack_config.py`

### Issue: Excel file not found
**Solution:** Ensure `FlightTestData.xlsx` is in project root with sheet named "TestData"

### Issue: Import errors
**Solution:** Activate virtual environment and reinstall:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Issue: behave command not found
**Solution:** Install behave in virtual environment:
```bash
pip install behave
```

### Issue: Feature file not colored
**Solution:** Install Cucumber/Gherkin extension in your editor (VS Code, PyCharm)

## Best Practices

1. **Use virtual environment** - Isolate project dependencies
2. **No hardcoded values** - All test data from Excel
3. **Meaningful test names** - Clear purpose from name
4. **Tag tests appropriately** - Enable selective execution
5. **Capture screenshots** - Aid debugging failures
6. **Keep tests independent** - Each test runs standalone
7. **Use Page Object Model** - Maintainable code structure

## CI/CD Integration

### GitHub Actions Example
```yaml
name: Test Automation

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.10'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Run pytest tests
      run: pytest test_flight_booking.py -v
    
    - name: Run BDD tests
      run: behave
    
    - name: Upload screenshots
      uses: actions/upload-artifact@v2
      if: always()
      with:
        name: screenshots
        path: '*.png'
```

## Resources

- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [Behave Documentation](https://behave.readthedocs.io/)
- [BrowserStack Docs](https://www.browserstack.com/docs)
- [openpyxl Documentation](https://openpyxl.readthedocs.io/)
- [pytest Documentation](https://docs.pytest.org/)
- [JSONPlaceholder API](https://jsonplaceholder.typicode.com/)

## License

This project is licensed under the MIT License.

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/new-feature`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push to branch (`git push origin feature/new-feature`)
5. Create Pull Request