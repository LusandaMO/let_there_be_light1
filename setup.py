#!/usr/bin/env python3
"""
Setup script for the Software Testing Automation Suite
This script helps beginners set up the testing environment
"""

import subprocess
import sys
import os

def print_banner():
    """Print welcome banner"""
    print("=" * 70)
    print("🧪 SOFTWARE TESTING AUTOMATION SUITE - SETUP")
    print("=" * 70)
    print("This script will help you set up everything needed to run the tests!")
    print()

def check_python():
    """Check Python version"""
    print("🐍 Checking Python installation...")
    
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required!")
        print(f"   Current version: {sys.version}")
        print("   Please install Python from: https://www.python.org/downloads/")
        return False
    
    print(f"✅ Python {sys.version.split()[0]} is installed")
    return True

def install_requirements():
    """Install required packages"""
    print("\n📦 Installing required packages...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install packages: {e}")
        print("💡 Try running: pip install --user -r requirements.txt")
        return False

def test_imports():
    """Test if all required packages can be imported"""
    print("\n🔍 Testing package imports...")
    
    packages = [
        ("selenium", "Selenium WebDriver"),
        ("pytest", "Pytest testing framework"),
        ("webdriver_manager", "WebDriver Manager")
    ]
    
    all_good = True
    for package, description in packages:
        try:
            __import__(package)
            print(f"✅ {description}")
        except ImportError:
            print(f"❌ {description} - Import failed")
            all_good = False
    
    return all_good

def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")
    
    directories = ["reports"]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Created/verified: {directory}/")

def run_sample_test():
    """Run a quick sample test to verify everything works"""
    print("\n🧪 Running a quick test to verify setup...")
    
    try:
        result = subprocess.run([
            sys.executable, "-m", "pytest", 
            "tests/test_basic_functionality.py::TestBasicFunctionality::test_homepage_loads",
            "-v", "--tb=short"
        ], capture_output=True, text=True, timeout=60)
        
        if result.returncode == 0:
            print("✅ Sample test passed! Your setup is working correctly!")
            return True
        else:
            print("❌ Sample test failed. Here's the error:")
            print(result.stdout)
            print(result.stderr)
            return False
            
    except subprocess.TimeoutExpired:
        print("⏰ Test timed out - this might be a network issue")
        return False
    except Exception as e:
        print(f"❌ Error running sample test: {e}")
        return False

def main():
    """Main setup function"""
    print_banner()
    
    # Check Python version
    if not check_python():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("\n❌ Setup failed at package installation.")
        print("💡 Please try running 'pip install -r requirements.txt' manually")
        sys.exit(1)
    
    # Test imports
    if not test_imports():
        print("\n❌ Some packages failed to import.")
        print("💡 Try restarting your terminal and running this script again")
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Run sample test
    print("\n" + "=" * 50)
    user_input = input("🤔 Would you like to run a quick test to verify everything works? (y/n): ")
    
    if user_input.lower() in ['y', 'yes']:
        if run_sample_test():
            print("\n🎉 SETUP COMPLETE! Everything is working perfectly!")
        else:
            print("\n⚠️  Setup complete but sample test failed.")
            print("💡 You can still try running: python run_tests.py")
    else:
        print("\n✅ Setup complete! You can now run: python run_tests.py")
    
    print("\n" + "=" * 70)
    print("📖 Next steps:")
    print("   1. Run all tests: python run_tests.py")
    print("   2. Read the README.md file for detailed instructions")
    print("   3. Check the reports/ folder for test results")
    print("=" * 70)

if __name__ == "__main__":
    main()