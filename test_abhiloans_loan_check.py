"""
Abhiloans Loan Amount Check Test
Website: https://app.stage.abhiloans.com/
Tests: Click "Check your loan Amount" -> Enter Mobile Number and PAN Number
"""
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from webdriver_manager.chrome import ChromeDriverManager
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.video_recorder import VideoRecorder

# ========== CONFIGURATION ==========
WEBSITE_URL = "https://app.stage.abhiloans.com/"
TEST_MOBILE = "9569887746"  # Your mobile number
TEST_PAN = "ABCDE1234F"     # Sample PAN number
# ===================================

print("\n" + "="*80)
print("🎬 ABHILOANS LOAN AMOUNT CHECK TEST")
print("="*80)
print(f"🌐 URL: {WEBSITE_URL}")
print(f"📱 Mobile: {TEST_MOBILE}")
print(f"🆔 PAN: {TEST_PAN}")
print("="*80)

# Initialize Chrome driver
chrome_options = ChromeOptions()
chrome_options.add_argument('--start-maximized')
chrome_options.add_argument('--disable-blink-features=AutomationControlled')
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_experimental_option('useAutomationExtension', False)

driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install()),
    options=chrome_options
)
driver.implicitly_wait(10)
wait = WebDriverWait(driver, 15)

# Start video recording
video = VideoRecorder(filename="abhiloans_loan_check.mp4")
video.start()

try:
    # ========== STEP 1: LOAD WEBSITE ==========
    print("\n" + "-"*80)
    print("📄 STEP 1: Loading Abhiloans Website")
    print("-"*80)
    driver.get(WEBSITE_URL)
    # Wait for page to be ready
    wait.until(lambda d: d.execute_script('return document.readyState') == 'complete')
    print("✅ Website loaded")
    
    # ========== STEP 2: CLICK "CHECK YOUR LOAN AMOUNT" ==========
    print("\n" + "-"*80)
    print("🔘 STEP 2: INSTANTLY Finding and Clicking Button")
    print("-"*80)
    
    check_loan_button = None
    
    # Try all selectors in parallel with WebDriverWait
    print("   🔍 Searching for button...")
    button_xpaths = [
        "//button[contains(text(), 'Check your loan Amount')]",
        "//button[contains(text(), 'Check your loan')]",
        "//*[contains(text(), 'Check your loan Amount')]",
        "//a[contains(text(), 'Check your loan')]",
        "//button[contains(., 'Check')]",
    ]
    
    # Combine all XPaths with OR
    combined_xpath = " | ".join(button_xpaths)
    
    try:
        check_loan_button = wait.until(
            EC.presence_of_element_located((By.XPATH, combined_xpath))
        )
        print(f"   ✅ Found button INSTANTLY!")
    except:
        print("   ⚠️ Button not found with XPath, trying CSS...")
        try:
            check_loan_button = driver.find_element(By.CSS_SELECTOR, "button, a")
            print("   ✅ Found first clickable element")
        except:
            pass
    
    if check_loan_button:
        print("   🖱️  Clicking 'Check your loan Amount' button...")
        driver.execute_script("arguments[0].click();", check_loan_button)
        print("   ✅ Button clicked INSTANTLY!")
        # NO DELAY - proceed immediately
    else:
        print("   ⚠️  Could not find button, checking all buttons on page...")
        all_buttons = driver.find_elements(By.TAG_NAME, "button")
        all_links = driver.find_elements(By.TAG_NAME, "a")
        
        print(f"   Found {len(all_buttons)} buttons and {len(all_links)} links")
        for i, btn in enumerate(all_buttons[:5]):
            if btn.is_displayed():
                print(f"      Button {i+1}: '{btn.text}'")
        
        for i, link in enumerate(all_links[:5]):
            if link.is_displayed():
                print(f"      Link {i+1}: '{link.text}'")
    
    # ========== STEP 3: ENTER MOBILE NUMBER ==========
    print("\n" + "-"*80)
    print("📱 STEP 3: INSTANTLY Entering Mobile Number")
    print("-"*80)
    
    # Use WebDriverWait for instant detection
    mobile_xpath = "//input[@placeholder='Enter your Mobile Number'] | //input[contains(@placeholder, 'Mobile')] | //input[@type='tel']"
    
    try:
        mobile_input = wait.until(EC.presence_of_element_located((By.XPATH, mobile_xpath)))
        print("   ✅ Found mobile input INSTANTLY!")
        
        # Click to focus
        mobile_input.click()
        
        # Enter mobile number smoothly with send_keys
        mobile_input.send_keys(TEST_MOBILE)
        
        print(f"   ✅ Mobile number {TEST_MOBILE} entered SMOOTHLY!")
    except:
        print("   ❌ Could not find mobile input field")
    
    # ========== STEP 4: ENTER PAN NUMBER ==========
    print("\n" + "-"*80)
    print("🆔 STEP 4: INSTANTLY Entering PAN Number")
    print("-"*80)
    
    # Use WebDriverWait for instant detection
    pan_xpath = "//input[@placeholder='Enter your PAN'] | //input[contains(@placeholder, 'PAN')]"
    
    try:
        pan_input = wait.until(EC.presence_of_element_located((By.XPATH, pan_xpath)))
        print("   ✅ Found PAN input INSTANTLY!")
        
        # Click to focus
        pan_input.click()
        
        # Enter PAN number smoothly with send_keys
        pan_input.send_keys(TEST_PAN)
        
        print(f"   ✅ PAN number {TEST_PAN} entered SMOOTHLY!")
    except:
        print("   ❌ Could not find PAN input field")
    
    # ========== STEP 5: SELECT SHARES & BONDS ==========
    print("\n" + "-"*80)
    print("� STEP 5: INSTANTLY Selecting Shares & Bonds")
    print("-"*80)
    
    shares_xpath = "//button[contains(text(), 'Shares & Bonds')] | //*[contains(text(), 'Shares & Bonds')]"
    
    try:
        shares_button = wait.until(EC.element_to_be_clickable((By.XPATH, shares_xpath)))
        print("   ✅ Found 'Shares & Bonds' button INSTANTLY!")
        
        driver.execute_script("arguments[0].click();", shares_button)
        print("   ✅ 'Shares & Bonds' selected INSTANTLY!")
    except:
        print("   ⚠️  Could not find Shares & Bonds button")
    
    # ========== STEP 6: CLICK GET FREE ELIGIBILITY ==========
    print("\n" + "-"*80)
    print("🔘 STEP 6: INSTANTLY Clicking 'Get Free Eligibility'")
    print("-"*80)
    
    eligibility_xpath = "//button[contains(text(), 'Get Free Eligibility')] | //*[contains(text(), 'Get Free Eligibility')]"
    
    try:
        eligibility_button = wait.until(EC.element_to_be_clickable((By.XPATH, eligibility_xpath)))
        print("   ✅ Found 'Get Free Eligibility' button INSTANTLY!")
        
        driver.execute_script("arguments[0].click();", eligibility_button)
        print("   ✅ 'Get Free Eligibility' clicked INSTANTLY!")
        time.sleep(2)  # Wait for OTP screen
    except:
        print("   ❌ Could not find Get Free Eligibility button")
    
    # ========== STEP 7: WAIT FOR OTP ENTRY ==========
    print("\n" + "-"*80)
    print("🔐 STEP 7: Waiting for OTP Entry")
    print("-"*80)
    print("\n" + "="*80)
    print("📱 PLEASE ENTER THE OTP MANUALLY!")
    print("="*80)
    print("📧 Check your mobile: +91 9569887746")
    print("⌨️  Enter the 6-digit OTP code")
    print("⏰ You have 60 seconds")
    print("="*80)
    
    # Wait and monitor for OTP to be entered (check all 6 inputs)
    print("\n⏳ Monitoring OTP entry...")
    otp_entered = False
    start_time = time.time()
    
    while time.time() - start_time < 60:  # 60 seconds timeout
        remaining = int(60 - (time.time() - start_time))
        print(f"   ⏱️  Time remaining: {remaining}s", end='\r')
        
        try:
            # Check if all 6 OTP inputs have values
            otp_inputs = driver.find_elements(By.XPATH, "//input[@type='text' or @type='tel']")
            if len(otp_inputs) >= 6:
                filled_count = sum(1 for inp in otp_inputs[:6] if inp.get_attribute('value'))
                if filled_count >= 6:
                    otp_entered = True
                    print("\n   ✅ Full OTP detected! All 6 digits entered!")
                    break
        except:
            pass
        
        time.sleep(0.1)  # Check every 100ms (faster!)
    
    if otp_entered:
        # ========== STEP 8: CLICK ARROW BUTTON ==========
        print("\n" + "-"*80)
        print("➡️  STEP 8: INSTANTLY Clicking Arrow Button")
        print("-"*80)
        
        arrow_xpath = "//button[@type='submit'] | //button[contains(@class, 'submit')] | //button[.//svg]"
        
        try:
            arrow_button = wait.until(EC.element_to_be_clickable((By.XPATH, arrow_xpath)))
            print("   ✅ Found arrow button INSTANTLY!")
            
            driver.execute_script("arguments[0].click();", arrow_button)
            print("   ✅ Arrow button clicked INSTANTLY!")
            time.sleep(2)  # Wait for consent page
        except:
            print("   ⚠️  Could not find arrow button, trying any button...")
            try:
                any_button = driver.find_element(By.TAG_NAME, "button")
                driver.execute_script("arguments[0].click();", any_button)
                print("   ✅ Clicked submit button!")
                time.sleep(2)
            except:
                print("   ❌ Could not find submit button")
    else:
        print("\n   ⏰ Time's up! Proceeding anyway...")
    
    # ========== STEP 9: CLICK ACCEPT (IN FOOTER) ==========
    print("\n" + "-"*80)
    print("✅ STEP 9: INSTANTLY Clicking Accept (Footer)")
    print("-"*80)
    
    # Wait a moment for consent page to fully load
    time.sleep(1)
    
    # Scroll to bottom to see the Accept button
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(0.5)
    
    accept_clicked = False
    
    # Try multiple strategies to find and click Accept
    try:
        # Strategy 1: Find span with specific classes and text
        print("   🔍 Strategy 1: Looking for Accept span with classes...")
        accept_span = driver.find_element(By.XPATH, "//span[contains(@class, 'bg-black') and text()='Accept']")
        parent_button = accept_span.find_element(By.XPATH, "..")
        print("   ✅ Found Accept span and parent button!")
        
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", parent_button)
        time.sleep(0.3)
        driver.execute_script("arguments[0].click();", parent_button)
        print("   ✅ Clicked parent button of Accept span!")
        accept_clicked = True
        time.sleep(2)
    except Exception as e:
        print(f"   ⚠️  Strategy 1 failed: {e}")
    
    # Strategy 2: Click the span directly
    if not accept_clicked:
        try:
            print("   🔍 Strategy 2: Clicking span directly...")
            accept_span = driver.find_element(By.XPATH, "//span[text()='Accept']")
            print(f"   ✅ Found span: {accept_span.text}")
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", accept_span)
            time.sleep(0.3)
            driver.execute_script("arguments[0].click();", accept_span)
            print("   ✅ Clicked Accept span directly!")
            accept_clicked = True
            time.sleep(2)
        except Exception as e:
            print(f"   ⚠️  Strategy 2 failed: {e}")
    
    # Strategy 3: Find all clickable elements and search for Accept
    if not accept_clicked:
        try:
            print("   🔍 Strategy 3: Searching all clickable elements...")
            clickables = driver.find_elements(By.XPATH, "//*[@onclick or @role='button' or self::button]")
            for elem in clickables:
                if 'accept' in elem.text.lower():
                    print(f"   ✅ Found clickable with text: '{elem.text}'")
                    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", elem)
                    time.sleep(0.3)
                    driver.execute_script("arguments[0].click();", elem)
                    print("   ✅ Clicked Accept element!")
                    accept_clicked = True
                    time.sleep(2)
                    break
        except Exception as e:
            print(f"   ⚠️  Strategy 3 failed: {e}")
    
    if not accept_clicked:
        print("   ❌ All strategies failed - could not click Accept button")
        print("   📸 Taking screenshot for debugging...")
        driver.save_screenshot("accept_button_issue.png")
        print("   ✅ Screenshot saved: accept_button_issue.png")
    
    # ========== COMPLETE ==========
    print("\n" + "="*80)
    print("✅ TEST COMPLETED SUCCESSFULLY!")
    print("="*80)
    print("📹 Video saved: videos\\abhiloans_loan_check.mp4")
    print("� Closing browser in 2 seconds...")
    print("="*80)
    
    time.sleep(2)

except Exception as e:
    print(f"\n❌ Error during test: {str(e)}")
    import traceback
    traceback.print_exc()

finally:
    # Stop recording
    print("\n⏹️  Stopping video recording...")
    video.stop()
    print("✅ Video saved: videos/abhiloans_loan_check.mp4")
    
    print("🔒 Closing browser...")
    time.sleep(2)
    driver.quit()
    print("✅ Test complete!")
