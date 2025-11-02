"""
Test configuration and settings
"""
import os
from datetime import datetime

# Base paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIDEOS_DIR = os.path.join(BASE_DIR, "videos")
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "screenshots")
REPORTS_DIR = os.path.join(BASE_DIR, "test-results")

# Create directories
for directory in [VIDEOS_DIR, SCREENSHOTS_DIR, REPORTS_DIR]:
    os.makedirs(directory, exist_ok=True)

# API Configuration
API_BASE_URL = "http://localhost:5000/api"
TEST_PAGE_PATH = os.path.join(BASE_DIR, "test_page", "index.html")
TEST_PAGE_URL = f"file:///{TEST_PAGE_PATH.replace(os.sep, '/')}"

# Browser Configuration
BROWSER = "chrome"  # Options: chrome, firefox, edge
HEADLESS = False  # Set to True to run without GUI
IMPLICIT_WAIT = 10  # seconds
PAGE_LOAD_TIMEOUT = 30  # seconds

# Video Recording Configuration
VIDEO_FPS = 20.0
RECORD_VIDEOS = True  # Set to False to disable video recording

# Screenshot Configuration
TAKE_SCREENSHOTS = True
SCREENSHOT_ON_FAILURE = True

# Test Data
TEST_USERS = {
    "valid": {
        "username": "admin",
        "password": "password123"
    },
    "invalid": {
        "username": "invalid_user",
        "password": "wrong_password"
    }
}

TEST_FORM_DATA = {
    "fullName": "John Doe",
    "email": "john.doe@example.com",
    "age": "30",
    "country": "us",
    "gender": "male",
    "comments": "This is a test comment for automation testing."
}

# Timeouts and Waits
DEFAULT_WAIT = 10
LONG_WAIT = 30
SHORT_WAIT = 5

# Report Configuration
REPORT_TITLE = "UI Automation Test Report"
REPORT_DESCRIPTION = "Comprehensive UI automation testing with Selenium"

def get_timestamp():
    """Get current timestamp for filenames"""
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def get_video_path(test_name):
    """Get video file path for a test"""
    return os.path.join(VIDEOS_DIR, f"{test_name}_{get_timestamp()}.mp4")

def get_screenshot_path(test_name):
    """Get screenshot file path for a test"""
    return os.path.join(SCREENSHOTS_DIR, f"{test_name}_{get_timestamp()}.png")
