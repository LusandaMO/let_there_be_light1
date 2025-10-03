import pytest
from selenium.webdriver.common.by import By
from utils.base_page import BasePage
import time

class TestBasicFunctionality:
    """Test basic website functionality"""
    
    def test_homepage_loads(self, driver, base_url):
        """Test that the homepage loads successfully"""
        driver.get(base_url)
        assert "The Internet" in driver.title
        
        # Check that main heading is present
        heading = driver.find_element(By.TAG_NAME, "h1")
        assert "Welcome to the-internet" in heading.text
    
    def test_all_links_are_clickable(self, driver, base_url):
        """Test that all main navigation links are present and clickable"""
        driver.get(base_url)
        
        # Find all links on the homepage
        links = driver.find_elements(By.CSS_SELECTOR, "ul li a")
        
        # Verify we have multiple test links
        assert len(links) > 10, "Should have multiple test scenarios available"
        
        # Test first few links to ensure they're working
        test_links = ["A/B Testing", "Add/Remove Elements", "Basic Auth", "Checkboxes"]
        
        for link_text in test_links:
            link = driver.find_element(By.LINK_TEXT, link_text)
            assert link.is_displayed(), f"Link '{link_text}' should be visible"
            assert link.is_enabled(), f"Link '{link_text}' should be clickable"