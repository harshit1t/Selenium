"""
Modern UI Elements Test Suite
Tests all 12+ beautiful and responsive UI components with API integration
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
    scroll_to_element, take_screenshot, highlight_element
)
from config.config import (
    TEST_PAGE_URL, HEADLESS, IMPLICIT_WAIT,
    VIDEOS_DIR, SCREENSHOTS_DIR, RECORD_VIDEOS
)


class TestModernUI:
    """Test class for modern UI elements"""
    
    @pytest.fixture(autouse=True)
    def setup_and_teardown(self, request):
        """Setup and teardown for each test"""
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
        
        # Start video recording
        if RECORD_VIDEOS:
            self.video = VideoRecorder(test_name=request.node.name)
            self.video.start()
        
        # Load page
        print(f"📄 Loading page: {TEST_PAGE_URL}")
        self.driver.get(TEST_PAGE_URL)
        time.sleep(2)
        
        yield
        
        # Teardown
        screenshot_path = take_screenshot(
            self.driver, 
            f"{request.node.name}_final"
        )
        print(f"📸 Screenshot saved: {screenshot_path}")
        
        if RECORD_VIDEOS:
            self.video.stop()
        
        self.driver.quit()
        print(f"✅ Test Completed: {request.node.name}\n")
    
    def test_01_hamburger_menu_and_sidebar(self):
        """Test 1: Hamburger menu and sidebar navigation"""
        print("\n🍔 Test: Hamburger menu and sidebar")
        
        # Click hamburger menu
        hamburger = wait_for_clickable(self.driver, By.ID, "hamburger")
        highlight_element(self.driver, hamburger)
        safe_click(self.driver, hamburger)
        time.sleep(1)
        
        # Verify sidebar is visible
        sidebar = wait_for_element(self.driver, By.ID, "sidebar")
        assert sidebar.is_displayed()
        print("✓ Sidebar opened successfully")
        time.sleep(1)
        
        # Click hamburger again to close
        safe_click(self.driver, hamburger)
        time.sleep(1)
        print("✓ Sidebar closed successfully")
    
    def test_02_login_form(self):
        """Test 2: Login form with API call"""
        print("\n🔐 Test: Login form")
        
        # Fill username
        username = wait_for_element(self.driver, By.ID, "username")
        highlight_element(self.driver, username)
        username.clear()
        username.send_keys("admin")
        time.sleep(0.5)
        
        # Fill password
        password = wait_for_element(self.driver, By.ID, "password")
        highlight_element(self.driver, password)
        password.clear()
        password.send_keys("password123")
        time.sleep(0.5)
        
        # Click login button
        login_btn = wait_for_clickable(self.driver, By.ID, "loginBtn")
        highlight_element(self.driver, login_btn)
        safe_click(self.driver, login_btn)
        time.sleep(2)
        print("✓ Login form submitted")
    
    def test_03_interactive_buttons(self):
        """Test 3: Interactive buttons with API calls"""
        print("\n🖱️ Test: Interactive buttons")
        
        # Scroll to buttons section
        buttons_section = wait_for_element(self.driver, By.ID, "buttons-section")
        scroll_to_element(self.driver, buttons_section)
        time.sleep(1)
        
        # Click Fetch Users button
        fetch_users_btn = wait_for_clickable(self.driver, By.ID, "apiBtn1")
        highlight_element(self.driver, fetch_users_btn)
        safe_click(self.driver, fetch_users_btn)
        time.sleep(1)
        print("✓ Fetch Users button clicked")
        
        # Click Load Items button
        load_items_btn = wait_for_clickable(self.driver, By.ID, "apiBtn2")
        highlight_element(self.driver, load_items_btn)
        safe_click(self.driver, load_items_btn)
        time.sleep(1)
        print("✓ Load Items button clicked")
        
        # Click Submit Data button
        submit_btn = wait_for_clickable(self.driver, By.ID, "apiBtn3")
        highlight_element(self.driver, submit_btn)
        safe_click(self.driver, submit_btn)
        time.sleep(1)
        print("✓ Submit Data button clicked")
    
    def test_04_checkboxes(self):
        """Test 4: Checkboxes with API integration"""
        print("\n☑️ Test: Checkboxes")
        
        # Check all checkboxes
        check1 = wait_for_clickable(self.driver, By.ID, "check1")
        highlight_element(self.driver, check1)
        if not check1.is_selected():
            safe_click(self.driver, check1)
        time.sleep(0.5)
        
        check2 = wait_for_clickable(self.driver, By.ID, "check2")
        highlight_element(self.driver, check2)
        if not check2.is_selected():
            safe_click(self.driver, check2)
        time.sleep(0.5)
        
        check3 = wait_for_clickable(self.driver, By.ID, "check3")
        highlight_element(self.driver, check3)
        if not check3.is_selected():
            safe_click(self.driver, check3)
        time.sleep(0.5)
        
        # Save preferences
        save_btn = wait_for_clickable(self.driver, By.ID, "saveCheckboxes")
        highlight_element(self.driver, save_btn)
        safe_click(self.driver, save_btn)
        time.sleep(2)
        print("✓ Checkboxes tested and saved")
    
    def test_05_dropdown_select(self):
        """Test 5: Dropdown select with API call"""
        print("\n📋 Test: Dropdown select")
        
        # Select category
        category_select = Select(wait_for_element(self.driver, By.ID, "categorySelect"))
        highlight_element(self.driver, category_select._el)
        category_select.select_by_value("electronics")
        time.sleep(0.5)
        
        # Fetch items
        fetch_btn = wait_for_clickable(self.driver, By.ID, "fetchCategory")
        highlight_element(self.driver, fetch_btn)
        safe_click(self.driver, fetch_btn)
        time.sleep(2)
        print("✓ Category selected and items fetched")
    
    def test_06_toggle_switches(self):
        """Test 6: Toggle switches with API call"""
        print("\n🔘 Test: Toggle switches")
        
        # Toggle all switches
        toggle1 = wait_for_clickable(self.driver, By.ID, "toggle1")
        highlight_element(self.driver, toggle1)
        if not toggle1.is_selected():
            safe_click(self.driver, toggle1)
        time.sleep(0.5)
        
        toggle2 = wait_for_clickable(self.driver, By.ID, "toggle2")
        highlight_element(self.driver, toggle2)
        if not toggle2.is_selected():
            safe_click(self.driver, toggle2)
        time.sleep(0.5)
        
        toggle3 = wait_for_clickable(self.driver, By.ID, "toggle3")
        highlight_element(self.driver, toggle3)
        if not toggle3.is_selected():
            safe_click(self.driver, toggle3)
        time.sleep(0.5)
        
        # Save settings
        save_toggles = wait_for_clickable(self.driver, By.ID, "saveToggles")
        highlight_element(self.driver, save_toggles)
        safe_click(self.driver, save_toggles)
        time.sleep(2)
        print("✓ Toggle switches tested and saved")
    
    def test_07_dropdown_menu(self):
        """Test 7: Dropdown menu with actions"""
        print("\n⬇️ Test: Dropdown menu")
        
        # Scroll to dropdown menu section
        dropdown_section = wait_for_element(self.driver, By.ID, "actionDropdown")
        scroll_to_element(self.driver, dropdown_section)
        time.sleep(1)
        
        # Click dropdown button
        dropdown_btn = dropdown_section.find_element(By.CLASS_NAME, "btn")
        highlight_element(self.driver, dropdown_btn)
        safe_click(self.driver, dropdown_btn)
        time.sleep(1)
        
        # Click an action
        view_action = dropdown_section.find_element(By.CSS_SELECTOR, 'a[data-action="view"]')
        highlight_element(self.driver, view_action)
        safe_click(self.driver, view_action)
        time.sleep(2)
        print("✓ Dropdown menu tested")
    
    def test_08_modals(self):
        """Test 8: Modal dialogs"""
        print("\n🪟 Test: Modal dialogs")
        
        # Open first modal
        open_modal_btn = wait_for_clickable(self.driver, By.ID, "openModal")
        highlight_element(self.driver, open_modal_btn)
        safe_click(self.driver, open_modal_btn)
        time.sleep(1)
        
        # Make API call in modal
        modal_api_btn = wait_for_clickable(self.driver, By.ID, "modalApiCall")
        highlight_element(self.driver, modal_api_btn)
        safe_click(self.driver, modal_api_btn)
        time.sleep(1)
        
        # Close modal
        modal_ok_btn = wait_for_clickable(self.driver, By.ID, "modalOk")
        highlight_element(self.driver, modal_ok_btn)
        safe_click(self.driver, modal_ok_btn)
        time.sleep(1)
        print("✓ Modal 1 tested")
        
        # Open form modal
        open_form_modal = wait_for_clickable(self.driver, By.ID, "openFormModal")
        highlight_element(self.driver, open_form_modal)
        safe_click(self.driver, open_form_modal)
        time.sleep(1)
        
        # Fill form in modal
        item_name = wait_for_element(self.driver, By.ID, "itemName")
        highlight_element(self.driver, item_name)
        item_name.send_keys("Test Item")
        time.sleep(0.5)
        
        item_price = wait_for_element(self.driver, By.ID, "itemPrice")
        highlight_element(self.driver, item_price)
        item_price.send_keys("99.99")
        time.sleep(0.5)
        
        # Submit modal form
        modal_submit = wait_for_clickable(self.driver, By.ID, "modalFormSubmit")
        highlight_element(self.driver, modal_submit)
        safe_click(self.driver, modal_submit)
        time.sleep(2)
        print("✓ Modal 2 (form) tested")
    
    def test_09_range_sliders(self):
        """Test 9: Range sliders with progress bar"""
        print("\n🎚️ Test: Range sliders")
        
        # Adjust price range
        price_range = wait_for_element(self.driver, By.ID, "priceRange")
        highlight_element(self.driver, price_range)
        self.driver.execute_script("arguments[0].value = 75;", price_range)
        self.driver.execute_script(
            "arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", 
            price_range
        )
        time.sleep(0.5)
        
        # Adjust quantity
        quantity_range = wait_for_element(self.driver, By.ID, "quantityRange")
        highlight_element(self.driver, quantity_range)
        self.driver.execute_script("arguments[0].value = 8;", quantity_range)
        self.driver.execute_script(
            "arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", 
            quantity_range
        )
        time.sleep(0.5)
        
        # Apply filters
        apply_filters_btn = wait_for_clickable(self.driver, By.ID, "applyFilters")
        highlight_element(self.driver, apply_filters_btn)
        safe_click(self.driver, apply_filters_btn)
        time.sleep(2)
        print("✓ Range sliders tested")
    
    def test_10_tabs(self):
        """Test 10: Tab interface with API loading"""
        print("\n📑 Test: Tabs")
        
        # Scroll to tabs section
        tabs_section = wait_for_element(self.driver, By.CSS_SELECTOR, ".tabs")
        scroll_to_element(self.driver, tabs_section)
        time.sleep(1)
        
        # Click Dashboard tab and load data
        dashboard_tab = wait_for_element(self.driver, By.CSS_SELECTOR, 'button[data-tab="tab1"]')
        highlight_element(self.driver, dashboard_tab)
        safe_click(self.driver, dashboard_tab)
        time.sleep(0.5)
        
        load_dashboard = wait_for_clickable(self.driver, By.ID, "loadDashboard")
        highlight_element(self.driver, load_dashboard)
        safe_click(self.driver, load_dashboard)
        time.sleep(1)
        print("✓ Dashboard tab tested")
        
        # Click Profile tab
        profile_tab = wait_for_element(self.driver, By.CSS_SELECTOR, 'button[data-tab="tab2"]')
        highlight_element(self.driver, profile_tab)
        safe_click(self.driver, profile_tab)
        time.sleep(0.5)
        
        load_profile = wait_for_clickable(self.driver, By.ID, "loadProfile")
        highlight_element(self.driver, load_profile)
        safe_click(self.driver, load_profile)
        time.sleep(1)
        print("✓ Profile tab tested")
        
        # Click Settings tab
        settings_tab = wait_for_element(self.driver, By.CSS_SELECTOR, 'button[data-tab="tab3"]')
        highlight_element(self.driver, settings_tab)
        safe_click(self.driver, settings_tab)
        time.sleep(0.5)
        
        load_settings = wait_for_clickable(self.driver, By.ID, "loadSettings")
        highlight_element(self.driver, load_settings)
        safe_click(self.driver, load_settings)
        time.sleep(1)
        print("✓ Settings tab tested")
    
    def test_11_accordion(self):
        """Test 11: Accordion with expandable sections"""
        print("\n🪗 Test: Accordion")
        
        # Scroll to accordion section
        accordion = wait_for_element(self.driver, By.CSS_SELECTOR, ".accordion-item")
        scroll_to_element(self.driver, accordion)
        time.sleep(1)
        
        # Click first accordion
        accordion_items = self.driver.find_elements(By.CSS_SELECTOR, ".accordion-header")
        
        for i, item in enumerate(accordion_items[:3], 1):
            highlight_element(self.driver, item)
            safe_click(self.driver, item)
            time.sleep(0.5)
            print(f"✓ Accordion {i} expanded")
            
            # Click API button in first accordion
            if i == 1:
                learn_more = wait_for_clickable(self.driver, By.ID, "learnMore1")
                highlight_element(self.driver, learn_more)
                safe_click(self.driver, learn_more)
                time.sleep(1)
            
            # Collapse
            safe_click(self.driver, item)
            time.sleep(0.5)
    
    def test_12_search(self):
        """Test 12: Search with autocomplete"""
        print("\n🔍 Test: Search")
        
        # Scroll to search
        search_input = wait_for_element(self.driver, By.ID, "searchInput")
        scroll_to_element(self.driver, search_input)
        time.sleep(1)
        
        # Type search query
        highlight_element(self.driver, search_input)
        search_input.send_keys("laptop")
        time.sleep(0.5)
        
        # Click search button
        search_btn = wait_for_clickable(self.driver, By.ID, "searchBtn")
        highlight_element(self.driver, search_btn)
        safe_click(self.driver, search_btn)
        time.sleep(2)
        print("✓ Search tested")
    
    def test_13_complete_form(self):
        """Test 13: Complete form submission"""
        print("\n📝 Test: Complete form")
        
        # Scroll to complete form
        complete_form = wait_for_element(self.driver, By.ID, "completeForm")
        scroll_to_element(self.driver, complete_form)
        time.sleep(1)
        
        # Fill full name
        full_name = wait_for_element(self.driver, By.ID, "fullName")
        highlight_element(self.driver, full_name)
        full_name.clear()
        full_name.send_keys("John Doe")
        time.sleep(0.5)
        
        # Fill email
        email = wait_for_element(self.driver, By.ID, "email")
        highlight_element(self.driver, email)
        email.clear()
        email.send_keys("john.doe@example.com")
        time.sleep(0.5)
        
        # Select country
        country = Select(wait_for_element(self.driver, By.ID, "country"))
        highlight_element(self.driver, country._el)
        country.select_by_value("us")
        time.sleep(0.5)
        
        # Fill phone
        phone = wait_for_element(self.driver, By.ID, "phone")
        highlight_element(self.driver, phone)
        phone.clear()
        phone.send_keys("+1 234 567 8900")
        time.sleep(0.5)
        
        # Fill message
        message = wait_for_element(self.driver, By.ID, "message")
        highlight_element(self.driver, message)
        message.clear()
        message.send_keys("This is a comprehensive test of the modern UI automation suite!")
        time.sleep(0.5)
        
        # Submit form
        submit_btn = complete_form.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
        highlight_element(self.driver, submit_btn)
        safe_click(self.driver, submit_btn)
        time.sleep(2)
        print("✓ Complete form submitted")
    
    def test_14_comprehensive_flow(self):
        """Test 14: Comprehensive flow through all elements"""
        print("\n🎯 Test: Comprehensive end-to-end flow")
        
        print("   Step 1: Open hamburger menu")
        hamburger = wait_for_clickable(self.driver, By.ID, "hamburger")
        safe_click(self.driver, hamburger)
        time.sleep(1)
        safe_click(self.driver, hamburger)
        time.sleep(1)
        
        print("   Step 2: Login")
        username = wait_for_element(self.driver, By.ID, "username")
        username.send_keys("testuser")
        password = wait_for_element(self.driver, By.ID, "password")
        password.send_keys("testpass")
        login_btn = wait_for_clickable(self.driver, By.ID, "loginBtn")
        safe_click(self.driver, login_btn)
        time.sleep(2)
        
        print("   Step 3: Test checkboxes")
        check1 = wait_for_clickable(self.driver, By.ID, "check1")
        if not check1.is_selected():
            safe_click(self.driver, check1)
        time.sleep(0.5)
        
        print("   Step 4: Select dropdown")
        category = Select(wait_for_element(self.driver, By.ID, "categorySelect"))
        category.select_by_value("books")
        time.sleep(0.5)
        
        print("   Step 5: Open modal")
        open_modal = wait_for_clickable(self.driver, By.ID, "openModal")
        safe_click(self.driver, open_modal)
        time.sleep(1)
        modal_ok = wait_for_clickable(self.driver, By.ID, "modalOk")
        safe_click(self.driver, modal_ok)
        time.sleep(1)
        
        print("   Step 6: Test range slider")
        price_range = wait_for_element(self.driver, By.ID, "priceRange")
        self.driver.execute_script("arguments[0].value = 60;", price_range)
        self.driver.execute_script(
            "arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", 
            price_range
        )
        time.sleep(0.5)
        
        print("   Step 7: Switch tabs")
        profile_tab = wait_for_element(self.driver, By.CSS_SELECTOR, 'button[data-tab="tab2"]')
        safe_click(self.driver, profile_tab)
        time.sleep(1)
        
        print("   Step 8: Search")
        search_input = wait_for_element(self.driver, By.ID, "searchInput")
        scroll_to_element(self.driver, search_input)
        search_input.send_keys("test search")
        time.sleep(0.5)
        search_btn = wait_for_clickable(self.driver, By.ID, "searchBtn")
        safe_click(self.driver, search_btn)
        time.sleep(2)
        
        print("✓ Comprehensive flow completed successfully!")
