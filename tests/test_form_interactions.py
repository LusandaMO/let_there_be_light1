import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.base_page import BasePage
import time

class TestFormInteractions:
    """Test form filling and interactions"""
    
    def test_login_form(self, driver, base_url):
        """Test login functionality"""
        # Navigate to login page
        driver.get(f"{base_url}/login")
        
        # Find username and password fields
        username_field = driver.find_element(By.ID, "username")
        password_field = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        
        # Test valid login
        username_field.send_keys("tomsmith")
        password_field.send_keys("SuperSecretPassword!")
        login_button.click()
        
        # Verify successful login
        success_message = driver.find_element(By.CSS_SELECTOR, ".flash.success")
        assert "You logged into a secure area!" in success_message.text
        
        # Test logout
        logout_button = driver.find_element(By.CSS_SELECTOR, "a[href='/logout']")
        logout_button.click()
        
        # Verify logout
        logout_message = driver.find_element(By.CSS_SELECTOR, ".flash.success")
        assert "You logged out of the secure area!" in logout_message.text
    
    def test_invalid_login(self, driver, base_url):
        """Test login with invalid credentials"""
        driver.get(f"{base_url}/login")
        
        username_field = driver.find_element(By.ID, "username")
        password_field = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        
        # Test invalid login
        username_field.send_keys("invaliduser")
        password_field.send_keys("wrongpassword")
        login_button.click()
        
        # Verify error message
        wait = WebDriverWait(driver, 10)
        error_message = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".flash")))
        assert "Your username is invalid!" in error_message.text
    
    def test_checkboxes(self, driver, base_url):
        """Test checkbox interactions"""
        driver.get(f"{base_url}/checkboxes")
        
        checkboxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
        assert len(checkboxes) == 2, "Should have exactly 2 checkboxes"
        
        # Test checkbox 1 (initially unchecked)
        checkbox1 = checkboxes[0]
        assert not checkbox1.is_selected(), "Checkbox 1 should be initially unchecked"
        
        checkbox1.click()
        assert checkbox1.is_selected(), "Checkbox 1 should be checked after click"
        
        # Test checkbox 2 (initially checked)
        checkbox2 = checkboxes[1]
        assert checkbox2.is_selected(), "Checkbox 2 should be initially checked"
        
        checkbox2.click()
        assert not checkbox2.is_selected(), "Checkbox 2 should be unchecked after click"
    
    def test_dropdown(self, driver, base_url):
        """Test dropdown selection"""
        driver.get(f"{base_url}/dropdown")
        
        from selenium.webdriver.support.ui import Select
        
        dropdown = Select(driver.find_element(By.ID, "dropdown"))
        
        # Test selecting option 1
        dropdown.select_by_visible_text("Option 1")
        selected_option = dropdown.first_selected_option
        assert selected_option.text == "Option 1"
        
        # Test selecting option 2
        dropdown.select_by_value("2")
        selected_option = dropdown.first_selected_option
        assert selected_option.text == "Option 2"