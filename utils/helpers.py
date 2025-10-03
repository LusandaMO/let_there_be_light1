"""
Test utilities and helper functions
"""
import time

def generate_test_data():
    """Generate test data for forms"""
    return {
        "username": "testuser123",
        "password": "TestPassword123!",
        "email": "test@example.com",
        "first_name": "Test",
        "last_name": "User"
    }

def take_screenshot(driver, test_name):
    """Take screenshot for test documentation"""
    timestamp = str(int(time.time()))
    filename = f"reports/{test_name}_{timestamp}.png"
    driver.save_screenshot(filename)
    return filename