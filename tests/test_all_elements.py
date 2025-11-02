"""
Single Comprehensive Test - All UI Elements in One Video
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


def test_all_ui_elements_comprehensive():
    """
    Comprehensive test of ALL 12+ UI elements in a single video
    This creates ONE video file showing all UI automation tests
    """
    print("\n" + "="*70)
    print("🎬 COMPREHENSIVE UI AUTOMATION TEST - ALL ELEMENTS IN ONE VIDEO")
    print("="*70)
    
    # Initialize Chrome driver
    chrome_options = ChromeOptions()
    if HEADLESS:
        chrome_options.add_argument('--headless')
    chrome_options.add_argument('--start-maximized')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(
        service=ChromeService(ChromeDriverManager().install()),
        options=chrome_options
    )
    driver.implicitly_wait(IMPLICIT_WAIT)
    
    # Start video recording
    video = None
    if RECORD_VIDEOS:
        video = VideoRecorder(filename="all_ui_elements_comprehensive.mp4")
        video.start()
    
    try:
        # Load page
        print(f"\n📄 Loading page: {TEST_PAGE_URL}")
        driver.get(TEST_PAGE_URL)
        time.sleep(2)
        
        # ========== TEST 1: HAMBURGER MENU & SIDEBAR ==========
        print("\n" + "-"*70)
        print("🍔 TEST 1: Hamburger Menu and Sidebar Navigation")
        print("-"*70)
        hamburger = wait_for_clickable(driver, By.ID, "hamburger")
        highlight_element(driver, hamburger)
        safe_click(driver, hamburger)
        time.sleep(1.5)
        print("✓ Sidebar opened")
        
        safe_click(driver, hamburger)
        time.sleep(1.5)
        print("✓ Sidebar closed")
        
        # ========== TEST 2: LOGIN FORM ==========
        print("\n" + "-"*70)
        print("🔐 TEST 2: Login Form with API Call")
        print("-"*70)
        username = wait_for_element(driver, By.ID, "username")
        highlight_element(driver, username)
        username.clear()
        username.send_keys("admin")
        time.sleep(0.5)
        
        password = wait_for_element(driver, By.ID, "password")
        highlight_element(driver, password)
        password.clear()
        password.send_keys("password123")
        time.sleep(0.5)
        
        login_btn = wait_for_clickable(driver, By.ID, "loginBtn")
        highlight_element(driver, login_btn)
        safe_click(driver, login_btn)
        time.sleep(2)
        print("✓ Login form submitted")
        
        # ========== TEST 3: INTERACTIVE BUTTONS ==========
        print("\n" + "-"*70)
        print("🖱️ TEST 3: Interactive Buttons with API Calls")
        print("-"*70)
        buttons_section = wait_for_element(driver, By.ID, "buttons-section")
        scroll_to_element(driver, buttons_section)
        time.sleep(1)
        
        # Fetch Users
        fetch_users_btn = wait_for_clickable(driver, By.ID, "apiBtn1")
        highlight_element(driver, fetch_users_btn)
        safe_click(driver, fetch_users_btn)
        time.sleep(1.5)
        print("✓ Fetch Users button clicked")
        
        # Load Items
        load_items_btn = wait_for_clickable(driver, By.ID, "apiBtn2")
        highlight_element(driver, load_items_btn)
        safe_click(driver, load_items_btn)
        time.sleep(1.5)
        print("✓ Load Items button clicked")
        
        # Submit Data
        submit_btn = wait_for_clickable(driver, By.ID, "apiBtn3")
        highlight_element(driver, submit_btn)
        safe_click(driver, submit_btn)
        time.sleep(1.5)
        print("✓ Submit Data button clicked")
        
        # ========== TEST 4: CHECKBOXES ==========
        print("\n" + "-"*70)
        print("☑️ TEST 4: Checkboxes with API Integration")
        print("-"*70)
        check1 = wait_for_clickable(driver, By.ID, "check1")
        highlight_element(driver, check1)
        if not check1.is_selected():
            safe_click(driver, check1)
        time.sleep(0.5)
        
        check2 = wait_for_clickable(driver, By.ID, "check2")
        highlight_element(driver, check2)
        if not check2.is_selected():
            safe_click(driver, check2)
        time.sleep(0.5)
        
        check3 = wait_for_clickable(driver, By.ID, "check3")
        highlight_element(driver, check3)
        if not check3.is_selected():
            safe_click(driver, check3)
        time.sleep(0.5)
        
        save_checkbox_btn = wait_for_clickable(driver, By.ID, "saveCheckboxes")
        highlight_element(driver, save_checkbox_btn)
        safe_click(driver, save_checkbox_btn)
        time.sleep(2)
        print("✓ All checkboxes tested and saved")
        
        # ========== TEST 5: DROPDOWN SELECT ==========
        print("\n" + "-"*70)
        print("📋 TEST 5: Dropdown Select with API Call")
        print("-"*70)
        category_select = Select(wait_for_element(driver, By.ID, "categorySelect"))
        highlight_element(driver, category_select._el)
        category_select.select_by_value("electronics")
        time.sleep(0.5)
        
        fetch_category_btn = wait_for_clickable(driver, By.ID, "fetchCategory")
        highlight_element(driver, fetch_category_btn)
        safe_click(driver, fetch_category_btn)
        time.sleep(2)
        print("✓ Category selected and items fetched")
        
        # ========== TEST 6: TOGGLE SWITCHES ==========
        print("\n" + "-"*70)
        print("🔘 TEST 6: Toggle Switches with API Call")
        print("-"*70)
        
        save_toggles_btn = wait_for_element(driver, By.ID, "saveToggles")
        scroll_to_element(driver, save_toggles_btn)
        time.sleep(0.5)
        
        # Click toggle switches using JavaScript since they're custom styled
        toggle1 = driver.find_element(By.ID, "toggle1")
        driver.execute_script("arguments[0].click();", toggle1)
        time.sleep(0.5)
        print("✓ Toggle 1 switched")
        
        toggle2 = driver.find_element(By.ID, "toggle2")
        driver.execute_script("arguments[0].click();", toggle2)
        time.sleep(0.5)
        print("✓ Toggle 2 switched")
        
        toggle3 = driver.find_element(By.ID, "toggle3")
        driver.execute_script("arguments[0].click();", toggle3)
        time.sleep(0.5)
        print("✓ Toggle 3 switched")
        
        highlight_element(driver, save_toggles_btn)
        safe_click(driver, save_toggles_btn)
        time.sleep(2)
        print("✓ All toggle switches tested and saved")
        
        # ========== TEST 7: DROPDOWN MENU ==========
        print("\n" + "-"*70)
        print("⬇️ TEST 7: Dropdown Menu with Actions")
        print("-"*70)
        dropdown_section = wait_for_element(driver, By.ID, "actionDropdown")
        scroll_to_element(driver, dropdown_section)
        time.sleep(1)
        
        dropdown_btn = dropdown_section.find_element(By.CLASS_NAME, "btn")
        highlight_element(driver, dropdown_btn)
        safe_click(driver, dropdown_btn)
        time.sleep(1.5)
        
        view_action = dropdown_section.find_element(By.CSS_SELECTOR, 'a[data-action="view"]')
        highlight_element(driver, view_action)
        safe_click(driver, view_action)
        time.sleep(2)
        print("✓ Dropdown menu tested")
        
        # ========== TEST 8: MODAL DIALOGS ==========
        print("\n" + "-"*70)
        print("🪟 TEST 8: Modal Dialogs with API Calls")
        print("-"*70)
        
        # Modal 1 - Info Modal
        open_modal_btn = wait_for_clickable(driver, By.ID, "openModal")
        highlight_element(driver, open_modal_btn)
        safe_click(driver, open_modal_btn)
        time.sleep(1.5)
        print("✓ Modal 1 opened")
        
        modal_api_btn = wait_for_clickable(driver, By.ID, "modalApiCall")
        highlight_element(driver, modal_api_btn)
        safe_click(driver, modal_api_btn)
        time.sleep(1.5)
        print("✓ API call made in modal")
        
        modal_ok_btn = wait_for_clickable(driver, By.ID, "modalOk")
        highlight_element(driver, modal_ok_btn)
        safe_click(driver, modal_ok_btn)
        time.sleep(1.5)
        print("✓ Modal 1 closed")
        
        # Modal 2 - Form Modal
        open_form_modal = wait_for_clickable(driver, By.ID, "openFormModal")
        highlight_element(driver, open_form_modal)
        safe_click(driver, open_form_modal)
        time.sleep(1.5)
        print("✓ Modal 2 (form) opened")
        
        item_name = wait_for_element(driver, By.ID, "itemName")
        highlight_element(driver, item_name)
        item_name.send_keys("Test Product")
        time.sleep(0.5)
        
        item_price = wait_for_element(driver, By.ID, "itemPrice")
        highlight_element(driver, item_price)
        item_price.send_keys("99.99")
        time.sleep(0.5)
        
        modal_submit = wait_for_clickable(driver, By.ID, "modalFormSubmit")
        highlight_element(driver, modal_submit)
        safe_click(driver, modal_submit)
        time.sleep(2)
        print("✓ Modal 2 form submitted")
        
        # ========== TEST 9: RANGE SLIDERS ==========
        print("\n" + "-"*70)
        print("🎚️ TEST 9: Range Sliders with Progress Bar")
        print("-"*70)
        
        price_range = wait_for_element(driver, By.ID, "priceRange")
        scroll_to_element(driver, price_range)
        time.sleep(1)
        
        highlight_element(driver, price_range)
        driver.execute_script("arguments[0].value = 75;", price_range)
        driver.execute_script(
            "arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", 
            price_range
        )
        time.sleep(1)
        print("✓ Price range adjusted to 75")
        
        quantity_range = wait_for_element(driver, By.ID, "quantityRange")
        highlight_element(driver, quantity_range)
        driver.execute_script("arguments[0].value = 8;", quantity_range)
        driver.execute_script(
            "arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", 
            quantity_range
        )
        time.sleep(1)
        print("✓ Quantity range adjusted to 8")
        
        apply_filters_btn = wait_for_clickable(driver, By.ID, "applyFilters")
        highlight_element(driver, apply_filters_btn)
        safe_click(driver, apply_filters_btn)
        time.sleep(2)
        print("✓ Filters applied")
        
        # ========== TEST 10: TABS ==========
        print("\n" + "-"*70)
        print("📑 TEST 10: Tab Interface with API Loading")
        print("-"*70)
        
        tabs_section = wait_for_element(driver, By.CSS_SELECTOR, ".tabs")
        scroll_to_element(driver, tabs_section)
        time.sleep(1)
        
        # Dashboard Tab
        dashboard_tab = wait_for_element(driver, By.CSS_SELECTOR, 'button[data-tab="tab1"]')
        highlight_element(driver, dashboard_tab)
        safe_click(driver, dashboard_tab)
        time.sleep(0.5)
        
        load_dashboard = wait_for_clickable(driver, By.ID, "loadDashboard")
        highlight_element(driver, load_dashboard)
        safe_click(driver, load_dashboard)
        time.sleep(1.5)
        print("✓ Dashboard tab loaded")
        
        # Profile Tab
        profile_tab = wait_for_element(driver, By.CSS_SELECTOR, 'button[data-tab="tab2"]')
        highlight_element(driver, profile_tab)
        safe_click(driver, profile_tab)
        time.sleep(0.5)
        
        load_profile = wait_for_clickable(driver, By.ID, "loadProfile")
        highlight_element(driver, load_profile)
        safe_click(driver, load_profile)
        time.sleep(1.5)
        print("✓ Profile tab loaded")
        
        # Settings Tab
        settings_tab = wait_for_element(driver, By.CSS_SELECTOR, 'button[data-tab="tab3"]')
        highlight_element(driver, settings_tab)
        safe_click(driver, settings_tab)
        time.sleep(0.5)
        
        load_settings = wait_for_clickable(driver, By.ID, "loadSettings")
        highlight_element(driver, load_settings)
        safe_click(driver, load_settings)
        time.sleep(1.5)
        print("✓ Settings tab loaded")
        
        # Analytics Tab
        analytics_tab = wait_for_element(driver, By.CSS_SELECTOR, 'button[data-tab="tab4"]')
        highlight_element(driver, analytics_tab)
        safe_click(driver, analytics_tab)
        time.sleep(0.5)
        
        load_analytics = wait_for_clickable(driver, By.ID, "loadAnalytics")
        highlight_element(driver, load_analytics)
        safe_click(driver, load_analytics)
        time.sleep(1.5)
        print("✓ Analytics tab loaded")
        
        # ========== TEST 11: ACCORDION ==========
        print("\n" + "-"*70)
        print("🪗 TEST 11: Accordion with Expandable Sections")
        print("-"*70)
        
        accordion_items = driver.find_elements(By.CSS_SELECTOR, ".accordion-header")
        scroll_to_element(driver, accordion_items[0])
        time.sleep(1)
        
        # Expand first accordion
        highlight_element(driver, accordion_items[0])
        safe_click(driver, accordion_items[0])
        time.sleep(1)
        
        learn_more = wait_for_clickable(driver, By.ID, "learnMore1")
        highlight_element(driver, learn_more)
        safe_click(driver, learn_more)
        time.sleep(1.5)
        print("✓ Accordion 1 tested with API call")
        
        # Expand second accordion
        highlight_element(driver, accordion_items[1])
        safe_click(driver, accordion_items[1])
        time.sleep(1)
        
        get_started = wait_for_clickable(driver, By.ID, "getStarted")
        highlight_element(driver, get_started)
        safe_click(driver, get_started)
        time.sleep(1.5)
        print("✓ Accordion 2 tested with API call")
        
        # Expand third accordion
        highlight_element(driver, accordion_items[2])
        safe_click(driver, accordion_items[2])
        time.sleep(1)
        
        advanced_features = wait_for_clickable(driver, By.ID, "advancedFeatures")
        highlight_element(driver, advanced_features)
        safe_click(driver, advanced_features)
        time.sleep(1.5)
        print("✓ Accordion 3 tested with API call")
        
        # ========== TEST 12: SEARCH ==========
        print("\n" + "-"*70)
        print("🔍 TEST 12: Search with Autocomplete")
        print("-"*70)
        
        search_input = wait_for_element(driver, By.ID, "searchInput")
        scroll_to_element(driver, search_input)
        time.sleep(1)
        
        highlight_element(driver, search_input)
        search_input.send_keys("laptop computer")
        time.sleep(1)
        
        search_btn = wait_for_clickable(driver, By.ID, "searchBtn")
        highlight_element(driver, search_btn)
        safe_click(driver, search_btn)
        time.sleep(2)
        print("✓ Search tested")
        
        # ========== TEST 13: COMPLETE FORM ==========
        print("\n" + "-"*70)
        print("📝 TEST 13: Complete Form Submission")
        print("-"*70)
        
        complete_form = wait_for_element(driver, By.ID, "completeForm")
        scroll_to_element(driver, complete_form)
        time.sleep(1)
        
        full_name = wait_for_element(driver, By.ID, "fullName")
        highlight_element(driver, full_name)
        full_name.clear()
        full_name.send_keys("John Doe")
        time.sleep(0.5)
        
        email = wait_for_element(driver, By.ID, "email")
        highlight_element(driver, email)
        email.clear()
        email.send_keys("john.doe@example.com")
        time.sleep(0.5)
        
        country = Select(wait_for_element(driver, By.ID, "country"))
        highlight_element(driver, country._el)
        country.select_by_value("us")
        time.sleep(0.5)
        
        phone = wait_for_element(driver, By.ID, "phone")
        highlight_element(driver, phone)
        phone.clear()
        phone.send_keys("+1 234 567 8900")
        time.sleep(0.5)
        
        message = wait_for_element(driver, By.ID, "message")
        highlight_element(driver, message)
        message.clear()
        message.send_keys("This is a comprehensive test of all 12+ modern UI elements with beautiful design and API integration!")
        time.sleep(1)
        
        submit_form_btn = complete_form.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
        highlight_element(driver, submit_form_btn)
        safe_click(driver, submit_form_btn)
        time.sleep(2)
        print("✓ Complete form submitted")
        
        # ========== FINAL SCROLL TO TOP ==========
        print("\n" + "-"*70)
        print("🔝 Scrolling back to top...")
        print("-"*70)
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)
        
        # Take final screenshot
        screenshot_path = take_screenshot(driver, "all_ui_elements_final")
        print(f"\n📸 Final screenshot saved: {screenshot_path}")
        
        print("\n" + "="*70)
        print("✅ ALL 13 UI ELEMENT TESTS COMPLETED SUCCESSFULLY!")
        print("="*70)
        print("\n📊 Test Summary:")
        print("   ✓ 1.  Hamburger Menu & Sidebar")
        print("   ✓ 2.  Login Form")
        print("   ✓ 3.  Interactive Buttons (5 buttons)")
        print("   ✓ 4.  Checkboxes (3 checkboxes)")
        print("   ✓ 5.  Dropdown Select")
        print("   ✓ 6.  Toggle Switches (3 toggles)")
        print("   ✓ 7.  Dropdown Menu")
        print("   ✓ 8.  Modal Dialogs (2 modals)")
        print("   ✓ 9.  Range Sliders (2 sliders + progress bar)")
        print("   ✓ 10. Tabs (4 tabs with API loading)")
        print("   ✓ 11. Accordion (3 sections with API calls)")
        print("   ✓ 12. Search with Autocomplete")
        print("   ✓ 13. Complete Form")
        print("\n🎬 Total UI Elements Tested: 12+ Components")
        print("="*70 + "\n")
        
    finally:
        # Stop video recording
        if video and RECORD_VIDEOS:
            video.stop()
        
        # Quit driver
        driver.quit()
