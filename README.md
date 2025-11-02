# UI Automation Testing with Selenium

A comprehensive UI automation testing project with video recording, testing various UI elements using Selenium and mock APIs.

## 🎯 Features

- ✅ **Comprehensive UI Testing**: Tests forms, buttons, dropdowns, tables, modals, and more
- 📹 **Video Recording**: Automatically records all test executions
- 🎭 **Mock API**: Flask-based mock API server for realistic testing
- 📊 **HTML Reports**: Beautiful HTML test reports with pytest-html
- 📸 **Screenshots**: Automatic screenshot capture
- 🎨 **Beautiful Test Page**: Fully styled HTML page with various UI elements
- 🔄 **Dynamic Content**: Tests AJAX calls and dynamic content loading

## 📁 Project Structure

```
selenium/
├── config/
│   └── config.py              # Configuration settings
├── mock_api/
│   └── app.py                 # Flask mock API server
├── test_page/
│   └── index.html             # Test HTML page with UI elements
├── tests/
│   ├── conftest.py            # Pytest configuration
│   └── test_ui_automation.py  # Main test suite
├── utils/
│   ├── helpers.py             # Selenium helper functions
│   └── video_recorder.py      # Video recording utility
├── videos/                    # Recorded test videos (auto-created)
├── screenshots/               # Test screenshots (auto-created)
├── test-results/              # HTML test reports (auto-created)
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Google Chrome browser
- pip (Python package manager)

### Installation

1. **Navigate to the project directory:**
   ```powershell
   cd "c:\Users\Harshit Tiwari\Desktop\selenium"
   ```

2. **Create a virtual environment (recommended):**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

## 🎮 Running the Tests

### Step 1: Start the Mock API Server

Open a PowerShell terminal and run:

```powershell
cd "c:\Users\Harshit Tiwari\Desktop\selenium"
python mock_api\app.py
```

The API server will start on `http://localhost:5000`

Keep this terminal running!

### Step 2: Run the Tests

Open a **NEW** PowerShell terminal and run:

```powershell
cd "c:\Users\Harshit Tiwari\Desktop\selenium"

# Activate virtual environment (if you created one)
.\venv\Scripts\Activate.ps1

# Run all tests
pytest tests\test_ui_automation.py -v --html=test-results\report.html --self-contained-html
```

### Run Specific Tests

```powershell
# Run a specific test
pytest tests\test_ui_automation.py::TestUIAutomation::test_01_page_title -v

# Run tests matching a pattern
pytest tests\test_ui_automation.py -k "login" -v

# Run without video recording (modify config.py: RECORD_VIDEOS = False)
pytest tests\test_ui_automation.py -v
```

## 📹 Video Recordings

All test executions are automatically recorded and saved to the `videos/` directory. Each video is named with the test name and timestamp:

```
videos/
├── test_01_page_title_20231101_143022.mp4
├── test_02_login_form_valid_20231101_143045.mp4
└── ...
```

## 📊 Test Reports

After running tests, open the HTML report:

```powershell
# Open the report in your default browser
start test-results\report.html
```

## 🧪 Test Cases

1. **test_01_page_title** - Verifies page title
2. **test_02_login_form_valid** - Tests login with valid credentials
3. **test_03_login_form_invalid** - Tests login with invalid credentials
4. **test_04_form_elements** - Tests all form elements (text, email, dropdown, radio, checkbox, textarea)
5. **test_05_search_functionality** - Tests search with API integration
6. **test_06_dynamic_content_loading** - Tests dynamic content loading with loading spinner
7. **test_07_table_interaction** - Tests table loading and interaction
8. **test_08_alerts_and_modals** - Tests JavaScript alerts, confirms, and modals
9. **test_09_comprehensive_flow** - End-to-end flow testing all features

## 🎨 Test Page Features

The test HTML page includes:

- **Login Form**: Username/password with remember me checkbox
- **Form Elements**: Text inputs, email, number, date, dropdown, radio buttons, checkboxes, textarea
- **Search**: Search functionality with API integration
- **Dynamic Content**: Load items dynamically with loading spinner
- **Data Table**: Load and display tabular data
- **Alerts & Modals**: JavaScript alerts, confirm dialogs, and custom modals
- **Beautiful UI**: Gradient background, hover effects, transitions

## 🔧 Configuration

Edit `config/config.py` to customize:

```python
# Browser Configuration
BROWSER = "chrome"  # Options: chrome, firefox, edge
HEADLESS = False    # Set True to run without GUI
IMPLICIT_WAIT = 10  # seconds

# Video Recording
VIDEO_FPS = 20.0
RECORD_VIDEOS = True  # Set False to disable

# Test Data
TEST_USERS = {
    "valid": {
        "username": "admin",
        "password": "password123"
    }
}
```

## 🌐 Mock API Endpoints

The mock API provides the following endpoints:

- `GET /` - API info
- `GET/POST /api/users` - User management
- `POST /api/login` - Login (admin/password123)
- `GET /api/items` - Get items list
- `POST /api/submit-form` - Submit form data
- `GET /api/search?q=query` - Search items
- `POST /api/upload` - File upload
- `GET /api/status/<code>` - Test HTTP status codes

## 📸 Screenshots

Screenshots are automatically captured:
- At the end of each test
- On test failures (if configured)

Saved to: `screenshots/`

## 🛠️ Troubleshooting

### ChromeDriver Issues
The project uses `webdriver-manager` to automatically download and manage ChromeDriver. If you encounter issues:

```powershell
pip install --upgrade webdriver-manager
```

### Port Already in Use
If port 5000 is already in use, edit `mock_api/app.py` and change:

```python
app.run(debug=True, port=5001, threaded=True)  # Changed to 5001
```

Also update `config/config.py`:
```python
API_BASE_URL = "http://localhost:5001/api"
```

### Video Recording Issues
If video recording fails, install:

```powershell
pip install --upgrade opencv-python Pillow
```

## 📝 Best Practices

1. **Always start the mock API server first**
2. **Keep tests independent** - Each test should work standalone
3. **Use explicit waits** - Helper functions handle waiting
4. **Review videos** - Check `videos/` folder for test execution recordings
5. **Check reports** - HTML reports provide detailed test results

## 🎯 Next Steps

- Add more complex test scenarios
- Integrate with CI/CD pipeline
- Add performance testing
- Add cross-browser testing (Firefox, Edge)
- Add mobile responsive testing
- Add accessibility testing

## 📚 Resources

- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Flask Documentation](https://flask.palletsprojects.com/)

## 📄 License

This project is for educational and testing purposes.

## 🤝 Contributing

Feel free to fork, modify, and use this project for your automation testing needs!

---

**Happy Testing! 🚀**
