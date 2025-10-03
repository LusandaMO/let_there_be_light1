"""
Simple connectivity test to verify basic setup
"""
import requests

def test_internet_connection():
    """Test that we can reach the test website"""
    try:
        response = requests.get("https://the-internet.herokuapp.com", timeout=10)
        assert response.status_code == 200
        assert "The Internet" in response.text
        print("✅ Successfully connected to test website!")
    except Exception as e:
        print(f"❌ Failed to connect to test website: {e}")
        raise

def test_basic_imports():
    """Test that all required packages can be imported"""
    try:
        import selenium
        print(f"✅ Selenium version: {selenium.__version__}")
        
        import pytest
        print(f"✅ Pytest version: {pytest.__version__}")
        
        from webdriver_manager.chrome import ChromeDriverManager
        print("✅ WebDriver Manager imported successfully")
        
        print("✅ All imports successful!")
        
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        raise

if __name__ == "__main__":
    print("🔍 Running basic connectivity tests...")
    print("=" * 50)
    
    test_basic_imports()
    print()
    test_internet_connection()
    
    print("=" * 50)
    print("🎉 Basic tests passed! Ready to run browser automation tests.")