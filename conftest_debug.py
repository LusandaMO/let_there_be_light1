import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import os

@pytest.fixture(scope="session")
def driver():
    """
    Create a WebDriver instance that will be shared across all tests.
    This fixture automatically manages ChromeDriver installation.
    Note: This version runs in visible mode for debugging.
    """
    chrome_options = Options()
    # Comment out the headless mode for debugging
    # chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--start-maximized")
    
    try:
        # Automatically download and setup ChromeDriver
        driver_path = ChromeDriverManager().install()
        
        # Fix for Windows path issues
        if os.name == 'nt':  # Windows
            # Find the actual chromedriver.exe
            driver_dir = os.path.dirname(driver_path)
            possible_paths = [
                os.path.join(driver_dir, 'chromedriver.exe'),
                os.path.join(driver_dir, 'chromedriver'),
                driver_path
            ]
            
            for path in possible_paths:
                if os.path.isfile(path):
                    driver_path = path
                    break
        
        service = Service(driver_path)
        driver = webdriver.Chrome(service=service, options=chrome_options)
    except Exception as e:
        print(f"Failed to create Chrome driver with WebDriver Manager: {e}")
        # Fallback: try to use system ChromeDriver
        try:
            driver = webdriver.Chrome(options=chrome_options)
        except Exception as e2:
            print(f"Fallback also failed: {e2}")
            raise Exception("Could not create Chrome WebDriver. Please ensure Chrome browser is installed.")
    
    # Set implicit wait
    driver.implicitly_wait(10)
    
    yield driver
    
    # Cleanup
    driver.quit()

@pytest.fixture(scope="session")
def base_url():
    """Base URL for the testing website"""
    return "https://the-internet.herokuapp.com"