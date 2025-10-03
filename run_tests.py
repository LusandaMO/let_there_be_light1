#!/usr/bin/env python3
"""
Main test runner script for the software testing automation project.
This script provides an easy way to run all tests with proper reporting.
"""

import subprocess
import sys
import os
from datetime import datetime

def run_tests():
    """Run all tests with HTML reporting"""
    
    # Create reports directory if it doesn't exist
    os.makedirs("reports", exist_ok=True)
    
    # Generate timestamp for report
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"reports/test_report_{timestamp}.html"
    
    print("🚀 Starting Software Testing Automation Suite...")
    print("=" * 60)
    print(f"📊 Report will be saved to: {report_file}")
    print("=" * 60)
    
    # Run pytest with HTML reporting
    cmd = [
        "python", "-m", "pytest",
        "tests/",
        "-v",  # verbose output
        "--html=" + report_file,
        "--self-contained-html",  # embed CSS/JS in HTML
        "--tb=short",  # shorter traceback format
        "-x"  # stop on first failure (remove this for full test run)
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        print("\n📋 Test Results Summary:")
        print("=" * 60)
        
        if result.returncode == 0:
            print("✅ All tests passed successfully!")
        else:
            print("❌ Some tests failed.")
            
        print(f"\n📄 Detailed report available at: {report_file}")
        print("\n💡 Test output:")
        print(result.stdout)
        
        if result.stderr:
            print("\n⚠️  Warnings/Errors:")
            print(result.stderr)
            
        return result.returncode
        
    except Exception as e:
        print(f"❌ Error running tests: {e}")
        return 1

def check_dependencies():
    """Check if required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    required_packages = ["selenium", "pytest", "pytest-html", "webdriver-manager"]
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace("-", "_"))
            print(f"✅ {package} is installed")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} is NOT installed")
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("💡 Run: pip install -r requirements.txt")
        return False
    
    print("✅ All dependencies are installed!")
    return True

if __name__ == "__main__":
    print("🧪 Software Testing Automation Suite")
    print("=" * 60)
    
    # Check dependencies first
    if not check_dependencies():
        print("\n❌ Please install missing dependencies before running tests.")
        sys.exit(1)
    
    # Run tests
    exit_code = run_tests()
    
    print("\n" + "=" * 60)
    if exit_code == 0:
        print("🎉 Test suite completed successfully!")
    else:
        print("❌ Test suite completed with failures.")
    
    sys.exit(exit_code)