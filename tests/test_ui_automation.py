"""
Comprehensive UI Automation Test Suite with Video Recording
Tests various UI elements using Selenium and Mock API
"""
import pytest
import time
import sys
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from webdriver_manager.chrome import ChromeDriverManager

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.video_recorder import VideoRecorder
from utils.helpers import (
    wait_for_element, wait_for_clickable, safe_click,
    scroll_to_element, take_screenshot, highlight_element,
    clear_and_send_keys, select_dropdown_by_value
)
from config.config import (
    TEST_PAGE_URL, HEADLESS, IMPLICIT_WAIT,
    TEST_USERS, TEST_FORM_DATA, VIDEOS_DIR, SCREENSHOTS_DIR,
    RECORD_VIDEOS, get_timestamp
)


class TestUIAutomation:
    """Main test class for UI automation"""
    
    @pytest.fixture(autouse=True)
    def setup_and_teardown(self, request):
        """Setup and teardown for each test"""
        # Setup
        print(f"\n{'='*60}")
        print(f"🚀 Starting Test: {request.node.name}")
        print(f"{'='*60}")
        
        # Initialize Chrome driver
        chrome_options = ChromeOptions()
        if HEADLESS:
            chrome_options.add_argument('--headless')
        chrome_options.add_argument('--start-maximized')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        
        self.driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=chrome_options
        )
        self.driver.implicitly_wait(IMPLICIT_WAIT)
        
        # Start video recording if enabled
        if RECORD_VIDEOS:
            video_filename = f"{request.node.name}_{get_timestamp()}.mp4"
            self.recorder = VideoRecorder(filename=video_filename)
            self.recorder.start()
            time.sleep(1)  # Give recorder time to start
        
        # Navigate to test page
        print(f"📄 Loading page: {TEST_PAGE_URL}")
        self.driver.get(TEST_PAGE_URL)
        time.sleep(2)  # Wait for page to load
        
        yield
        
        # Teardown
        screenshot_path = os.path.join(
            SCREENSHOTS_DIR, 
            f"{request.node.name}_final_{get_timestamp()}.png"
        )
        take_screenshot(self.driver, screenshot_path)
        
        # Stop video recording
        if RECORD_VIDEOS and hasattr(self, 'recorder'):
            time.sleep(1)
            self.recorder.stop()
        
        # Close browser
        self.driver.quit()
        print(f"✅ Test Completed: {request.node.name}\n")
    
    def test_01_page_title(self):
        """Test 1: Verify page title"""
        print("\n📋 Test: Verify page title")
        
        title_element = wait_for_element(self.driver, By.ID, "pageTitle")
        assert title_element is not None, "Page title element not found"
        
        title_text = title_element.text
        print(f"   Page title: {title_text}")
        assert "UI Automation Test Page" in title_text
        
        highlight_element(self.driver, title_element, 2)
        time.sleep(1)
    
    def test_02_login_form_valid(self):
        """Test 2: Test login with valid credentials"""
        print("\n🔐 Test: Login with valid credentials")
        
        # Scroll to login section
        login_section = wait_for_element(self.driver, By.ID, "loginSection")
        scroll_to_element(self.driver, login_section)
        time.sleep(1)
        
        # Enter username
        username_field = wait_for_element(self.driver, By.ID, "username")
        highlight_element(self.driver, username_field, 1)
        clear_and_send_keys(username_field, TEST_USERS["valid"]["username"])
        print(f"   Entered username: {TEST_USERS['valid']['username']}")
        time.sleep(1)
        
        # Enter password
        password_field = wait_for_element(self.driver, By.ID, "password")
        highlight_element(self.driver, password_field, 1)
        clear_and_send_keys(password_field, TEST_USERS["valid"]["password"])
        print(f"   Entered password: {'*' * len(TEST_USERS['valid']['password'])}")
        time.sleep(1)
        
        # Check remember me
        remember_checkbox = wait_for_element(self.driver, By.ID, "rememberMe")
        highlight_element(self.driver, remember_checkbox, 1)
        safe_click(self.driver, remember_checkbox)
        print("   Checked 'Remember Me'")
        time.sleep(1)
        
        # Click login button
        login_btn = wait_for_clickable(self.driver, By.ID, "loginBtn")
        highlight_element(self.driver, login_btn, 1)
        safe_click(self.driver, login_btn)
        print("   Clicked Login button")
        time.sleep(3)  # Wait for API response
        
        # Verify success message
        result = wait_for_element(self.driver, By.ID, "result")
        if result and result.is_displayed():
            result_text = result.text
            print(f"   Result: {result_text}")
            assert "successful" in result_text.lower()
    
    def test_03_login_form_invalid(self):
        """Test 3: Test login with invalid credentials"""
        print("\n🔐 Test: Login with invalid credentials")
        
        login_section = wait_for_element(self.driver, By.ID, "loginSection")
        scroll_to_element(self.driver, login_section)
        time.sleep(1)
        
        username_field = wait_for_element(self.driver, By.ID, "username")
        clear_and_send_keys(username_field, TEST_USERS["invalid"]["username"])
        time.sleep(0.5)
        
        password_field = wait_for_element(self.driver, By.ID, "password")
        clear_and_send_keys(password_field, TEST_USERS["invalid"]["password"])
        time.sleep(0.5)
        
        login_btn = wait_for_clickable(self.driver, By.ID, "loginBtn")
        safe_click(self.driver, login_btn)
        print("   Submitted invalid credentials")
        time.sleep(3)
        
        result = wait_for_element(self.driver, By.ID, "result")
        if result and result.is_displayed():
            result_text = result.text
            print(f"   Result: {result_text}")
            assert "invalid" in result_text.lower() or "error" in result_text.lower()
    
    def test_04_form_elements(self):
        """Test 4: Test all form elements"""
        print("\n📝 Test: Fill and submit form with various elements")
        
        # Scroll to form section
        form_section = wait_for_element(self.driver, By.ID, "formSection")
        scroll_to_element(self.driver, form_section)
        time.sleep(1)
        
        # Full Name
        full_name = wait_for_element(self.driver, By.ID, "fullName")
        highlight_element(self.driver, full_name, 1)
        clear_and_send_keys(full_name, TEST_FORM_DATA["fullName"])
        print(f"   Name: {TEST_FORM_DATA['fullName']}")
        time.sleep(0.5)
        
        # Email
        email = wait_for_element(self.driver, By.ID, "email")
        highlight_element(self.driver, email, 1)
        clear_and_send_keys(email, TEST_FORM_DATA["email"])
        print(f"   Email: {TEST_FORM_DATA['email']}")
        time.sleep(0.5)
        
        # Age
        age = wait_for_element(self.driver, By.ID, "age")
        highlight_element(self.driver, age, 1)
        clear_and_send_keys(age, TEST_FORM_DATA["age"])
        print(f"   Age: {TEST_FORM_DATA['age']}")
        time.sleep(0.5)
        
        # Date of Birth
        dob = wait_for_element(self.driver, By.ID, "dob")
        highlight_element(self.driver, dob, 1)
        dob.send_keys("01011990")
        print("   DOB: 01/01/1990")
        time.sleep(0.5)
        
        # Country dropdown
        country_select = wait_for_element(self.driver, By.ID, "country")
        highlight_element(self.driver, country_select, 1)
        select_dropdown_by_value(self.driver, country_select, TEST_FORM_DATA["country"])
        print(f"   Country: {TEST_FORM_DATA['country']}")
        time.sleep(0.5)
        
        # Gender radio button
        gender_radio = wait_for_element(
            self.driver, 
            By.XPATH, 
            f"//input[@name='gender'][@value='{TEST_FORM_DATA['gender']}']"
        )
        scroll_to_element(self.driver, gender_radio)
        highlight_element(self.driver, gender_radio, 1)
        safe_click(self.driver, gender_radio)
        print(f"   Gender: {TEST_FORM_DATA['gender']}")
        time.sleep(0.5)
        
        # Interests checkboxes
        interests = ["coding", "reading"]
        for interest in interests:
            checkbox = wait_for_element(
                self.driver,
                By.XPATH,
                f"//input[@name='interests'][@value='{interest}']"
            )
            scroll_to_element(self.driver, checkbox)
            highlight_element(self.driver, checkbox, 1)
            safe_click(self.driver, checkbox)
            print(f"   Interest: {interest}")
            time.sleep(0.5)
        
        # Comments
        comments = wait_for_element(self.driver, By.ID, "comments")
        scroll_to_element(self.driver, comments)
        highlight_element(self.driver, comments, 1)
        clear_and_send_keys(comments, TEST_FORM_DATA["comments"])
        print(f"   Comments: {TEST_FORM_DATA['comments']}")
        time.sleep(1)
        
        # Submit form
        submit_btn = wait_for_clickable(self.driver, By.ID, "submitFormBtn")
        scroll_to_element(self.driver, submit_btn)
        highlight_element(self.driver, submit_btn, 1)
        safe_click(self.driver, submit_btn)
        print("   Submitted form")
        time.sleep(3)
        
        # Verify result
        result = wait_for_element(self.driver, By.ID, "result")
        if result and result.is_displayed():
            print(f"   Result: {result.text}")
    
    def test_05_search_functionality(self):
        """Test 5: Test search functionality"""
        print("\n🔍 Test: Search functionality")
        
        # Scroll to search section
        search_section = wait_for_element(self.driver, By.ID, "searchSection")
        scroll_to_element(self.driver, search_section)
        time.sleep(1)
        
        # Enter search query
        search_input = wait_for_element(self.driver, By.ID, "searchInput")
        highlight_element(self.driver, search_input, 1)
        search_query = "Laptop"
        clear_and_send_keys(search_input, search_query)
        print(f"   Search query: {search_query}")
        time.sleep(1)
        
        # Click search button
        search_btn = wait_for_clickable(self.driver, By.ID, "searchBtn")
        highlight_element(self.driver, search_btn, 1)
        safe_click(self.driver, search_btn)
        print("   Clicked Search button")
        time.sleep(3)
        
        # Verify results
        search_results = wait_for_element(self.driver, By.ID, "searchResults")
        if search_results:
            results_text = search_results.text
            print(f"   Results: {results_text}")
            assert search_query in results_text
    
    def test_06_dynamic_content_loading(self):
        """Test 6: Test dynamic content loading"""
        print("\n⚡ Test: Dynamic content loading")
        
        # Scroll to dynamic section
        dynamic_section = wait_for_element(self.driver, By.ID, "dynamicSection")
        scroll_to_element(self.driver, dynamic_section)
        time.sleep(1)
        
        # Click load items button
        load_btn = wait_for_clickable(self.driver, By.ID, "loadItemsBtn")
        highlight_element(self.driver, load_btn, 1)
        safe_click(self.driver, load_btn)
        print("   Loading items...")
        time.sleep(3)
        
        # Wait for items to load
        items_container = wait_for_element(self.driver, By.ID, "itemsContainer")
        time.sleep(2)
        
        # Verify items loaded
        items = self.driver.find_elements(By.CLASS_NAME, "item-card")
        print(f"   Loaded {len(items)} items")
        assert len(items) > 0, "No items loaded"
        
        # Highlight each item
        for i, item in enumerate(items[:3]):  # Show first 3 items
            scroll_to_element(self.driver, item)
            highlight_element(self.driver, item, 1)
            print(f"   Item {i+1}: {item.text.split(chr(10))[0]}")
        
        time.sleep(1)
        
        # Test add item button
        add_btn = wait_for_clickable(self.driver, By.ID, "addItemBtn")
        scroll_to_element(self.driver, add_btn)
        highlight_element(self.driver, add_btn, 1)
        safe_click(self.driver, add_btn)
        print("   Added new item")
        time.sleep(2)
    
    def test_07_table_interaction(self):
        """Test 7: Test table loading and interaction"""
        print("\n📊 Test: Table interaction")
        
        # Scroll to table section
        table_section = wait_for_element(self.driver, By.ID, "tableSection")
        scroll_to_element(self.driver, table_section)
        time.sleep(1)
        
        # Load table
        load_table_btn = wait_for_clickable(self.driver, By.ID, "loadTableBtn")
        highlight_element(self.driver, load_table_btn, 1)
        safe_click(self.driver, load_table_btn)
        print("   Loading table...")
        time.sleep(3)
        
        # Verify table loaded
        table = wait_for_element(self.driver, By.ID, "itemsTable")
        assert table is not None, "Table not loaded"
        
        # Get table rows
        rows = self.driver.find_elements(By.XPATH, "//table[@id='itemsTable']//tbody//tr")
        print(f"   Table has {len(rows)} rows")
        
        # Highlight and interact with rows
        for i, row in enumerate(rows):
            scroll_to_element(self.driver, row)
            highlight_element(self.driver, row, 0.5)
            cells = row.find_elements(By.TAG_NAME, "td")
            if cells:
                row_data = " | ".join([cell.text for cell in cells[:3]])
                print(f"   Row {i+1}: {row_data}")
        
        time.sleep(2)
    
    def test_08_alerts_and_modals(self):
        """Test 8: Test alerts and modals"""
        print("\n⚠️  Test: Alerts and modals")
        
        # Scroll to alerts section
        alert_section = wait_for_element(self.driver, By.ID, "alertSection")
        scroll_to_element(self.driver, alert_section)
        time.sleep(1)
        
        # Test alert
        alert_btn = wait_for_clickable(self.driver, By.ID, "alertBtn")
        highlight_element(self.driver, alert_btn, 1)
        safe_click(self.driver, alert_btn)
        print("   Showing alert...")
        time.sleep(1)
        
        # Handle alert
        try:
            alert = self.driver.switch_to.alert
            alert_text = alert.text
            print(f"   Alert text: {alert_text}")
            alert.accept()
            print("   Alert accepted")
            time.sleep(1)
        except Exception as e:
            print(f"   No alert present: {e}")
        
        # Test confirm dialog
        confirm_btn = wait_for_clickable(self.driver, By.ID, "confirmBtn")
        highlight_element(self.driver, confirm_btn, 1)
        safe_click(self.driver, confirm_btn)
        print("   Showing confirm dialog...")
        time.sleep(1)
        
        try:
            confirm = self.driver.switch_to.alert
            confirm_text = confirm.text
            print(f"   Confirm text: {confirm_text}")
            confirm.accept()
            print("   Confirm accepted")
            time.sleep(2)
        except Exception as e:
            print(f"   No confirm dialog: {e}")
        
        # Test modal
        modal_btn = wait_for_clickable(self.driver, By.ID, "modalBtn")
        scroll_to_element(self.driver, modal_btn)
        highlight_element(self.driver, modal_btn, 1)
        safe_click(self.driver, modal_btn)
        print("   Opening modal...")
        time.sleep(2)
        
        # Close modal
        modal_ok_btn = wait_for_clickable(self.driver, By.ID, "modalOkBtn")
        highlight_element(self.driver, modal_ok_btn, 1)
        safe_click(self.driver, modal_ok_btn)
        print("   Modal closed")
        time.sleep(2)
    
    def test_09_comprehensive_flow(self):
        """Test 9: Comprehensive end-to-end flow"""
        print("\n🔄 Test: Comprehensive end-to-end flow")
        
        # Login
        print("   Step 1: Login")
        username = wait_for_element(self.driver, By.ID, "username")
        clear_and_send_keys(username, "admin")
        password = wait_for_element(self.driver, By.ID, "password")
        clear_and_send_keys(password, "password123")
        login_btn = wait_for_clickable(self.driver, By.ID, "loginBtn")
        safe_click(self.driver, login_btn)
        time.sleep(3)
        
        # Fill form
        print("   Step 2: Fill form")
        form_section = wait_for_element(self.driver, By.ID, "formSection")
        scroll_to_element(self.driver, form_section)
        time.sleep(1)
        
        full_name = wait_for_element(self.driver, By.ID, "fullName")
        clear_and_send_keys(full_name, "Test User")
        email = wait_for_element(self.driver, By.ID, "email")
        clear_and_send_keys(email, "test@example.com")
        time.sleep(1)
        
        # Search
        print("   Step 3: Search")
        search_section = wait_for_element(self.driver, By.ID, "searchSection")
        scroll_to_element(self.driver, search_section)
        search_input = wait_for_element(self.driver, By.ID, "searchInput")
        clear_and_send_keys(search_input, "Mouse")
        search_btn = wait_for_clickable(self.driver, By.ID, "searchBtn")
        safe_click(self.driver, search_btn)
        time.sleep(3)
        
        # Load dynamic content
        print("   Step 4: Load dynamic content")
        dynamic_section = wait_for_element(self.driver, By.ID, "dynamicSection")
        scroll_to_element(self.driver, dynamic_section)
        load_btn = wait_for_clickable(self.driver, By.ID, "loadItemsBtn")
        safe_click(self.driver, load_btn)
        time.sleep(3)
        
        # Load table
        print("   Step 5: Load table")
        table_section = wait_for_element(self.driver, By.ID, "tableSection")
        scroll_to_element(self.driver, table_section)
        load_table_btn = wait_for_clickable(self.driver, By.ID, "loadTableBtn")
        safe_click(self.driver, load_table_btn)
        time.sleep(3)
        
        print("   ✅ Comprehensive flow completed")


if __name__ == "__main__":
    # Run tests with pytest
    pytest.main([
        __file__,
        "-v",
        "--html=test-results/report.html",
        "--self-contained-html"
    ])
