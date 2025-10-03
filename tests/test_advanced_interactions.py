import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time

class TestAdvancedInteractions:
    """Test advanced UI interactions"""
    
    def test_drag_and_drop(self, driver, base_url):
        """Test drag and drop functionality"""
        driver.get(f"{base_url}/drag_and_drop")
        
        # Find source and target elements
        source = driver.find_element(By.ID, "column-a")
        target = driver.find_element(By.ID, "column-b")
        
        # Get initial text
        initial_source_text = source.find_element(By.TAG_NAME, "header").text
        initial_target_text = target.find_element(By.TAG_NAME, "header").text
        
        # Perform drag and drop
        actions = ActionChains(driver)
        actions.drag_and_drop(source, target).perform()
        
        # Wait a moment for the action to complete
        time.sleep(1)
        
        # Verify the elements have swapped
        final_source_text = source.find_element(By.TAG_NAME, "header").text
        final_target_text = target.find_element(By.TAG_NAME, "header").text
        
        assert final_source_text == initial_target_text
        assert final_target_text == initial_source_text
    
    def test_hoverable_elements(self, driver, base_url):
        """Test hover interactions"""
        driver.get(f"{base_url}/hovers")
        
        # Find all user avatars
        avatars = driver.find_elements(By.CSS_SELECTOR, ".figure")
        assert len(avatars) >= 3, "Should have at least 3 user avatars"
        
        # Test hovering over each avatar
        actions = ActionChains(driver)
        
        for i, avatar in enumerate(avatars[:3]):  # Test first 3 avatars
            # Hover over the avatar
            actions.move_to_element(avatar).perform()
            
            # Wait for hover effect
            time.sleep(0.5)
            
            # Check that user info is displayed
            user_info = avatar.find_element(By.CSS_SELECTOR, ".figcaption")
            assert user_info.is_displayed(), f"User info should be visible on hover for avatar {i+1}"
            
            # Check that the link is present
            user_link = avatar.find_element(By.CSS_SELECTOR, "a")
            assert user_link.is_displayed(), f"User link should be visible on hover for avatar {i+1}"
    
    def test_dynamic_loading(self, driver, base_url):
        """Test dynamic content loading"""
        driver.get(f"{base_url}/dynamic_loading/1")
        
        # Click start button
        start_button = driver.find_element(By.CSS_SELECTOR, "#start button")
        start_button.click()
        
        # Wait for loading to complete
        wait = WebDriverWait(driver, 15)
        
        # Wait for the loading bar to appear
        loading_bar = wait.until(EC.presence_of_element_located((By.ID, "loading")))
        
        # Wait for the loading bar to disappear
        wait.until(EC.invisibility_of_element_located((By.ID, "loading")))
        
        # Check that the result is displayed
        result = wait.until(EC.presence_of_element_located((By.ID, "finish")))
        assert result.is_displayed()
        assert "Hello World!" in result.text
    
    def test_file_upload(self, driver, base_url):
        """Test file upload functionality"""
        driver.get(f"{base_url}/upload")
        
        # Create a temporary test file
        import tempfile
        import os
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as temp_file:
            temp_file.write("This is a test file for upload automation.")
            temp_file_path = temp_file.name
        
        try:
            # Find file input and upload file
            file_input = driver.find_element(By.ID, "file-upload")
            file_input.send_keys(temp_file_path)
            
            # Click upload button
            upload_button = driver.find_element(By.ID, "file-submit")
            upload_button.click()
            
            # Wait for upload confirmation
            wait = WebDriverWait(driver, 10)
            success_message = wait.until(EC.presence_of_element_located((By.TAG_NAME, "h3")))
            
            assert "File Uploaded!" in success_message.text
            
            # Check uploaded file name is displayed
            uploaded_files = driver.find_element(By.ID, "uploaded-files")
            assert os.path.basename(temp_file_path) in uploaded_files.text
            
        finally:
            # Clean up temporary file
            if os.path.exists(temp_file_path):
                os.unlink(temp_file_path)
    
    def test_javascript_alerts(self, driver, base_url):
        """Test JavaScript alert handling"""
        driver.get(f"{base_url}/javascript_alerts")
        
        # Test JS Alert
        alert_button = driver.find_element(By.CSS_SELECTOR, "button[onclick='jsAlert()']")
        alert_button.click()
        
        # Handle the alert
        alert = driver.switch_to.alert
        alert_text = alert.text
        assert "I am a JS Alert" in alert_text
        alert.accept()
        
        # Check result
        result = driver.find_element(By.ID, "result")
        assert "You successfully clicked an alert" in result.text
        
        # Test JS Confirm - Accept
        confirm_button = driver.find_element(By.CSS_SELECTOR, "button[onclick='jsConfirm()']")
        confirm_button.click()
        
        confirm = driver.switch_to.alert
        assert "I am a JS Confirm" in confirm.text
        confirm.accept()
        
        result = driver.find_element(By.ID, "result")
        assert "You clicked: Ok" in result.text
        
        # Test JS Confirm - Dismiss
        confirm_button.click()
        confirm = driver.switch_to.alert
        confirm.dismiss()
        
        result = driver.find_element(By.ID, "result")
        assert "You clicked: Cancel" in result.text