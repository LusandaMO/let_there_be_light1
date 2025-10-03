#!/usr/bin/env python3
"""
Quick script to open the latest test report in your default browser
"""

import os
import glob
import webbrowser
from pathlib import Path

def open_latest_report():
    """Find and open the most recent test report"""
    
    reports_dir = Path("reports")
    
    if not reports_dir.exists():
        print("❌ No reports directory found!")
        print("💡 Run some tests first: python run_tests.py")
        return
    
    # Find all HTML reports
    html_files = list(reports_dir.glob("*.html"))
    
    if not html_files:
        print("❌ No test reports found!")
        print("💡 Run some tests first: python run_tests.py")
        return
    
    # Get the most recent report
    latest_report = max(html_files, key=os.path.getctime)
    
    print(f"🚀 Opening latest test report: {latest_report.name}")
    print(f"📍 Full path: {latest_report.absolute()}")
    
    # Open in default browser
    webbrowser.open(f"file://{latest_report.absolute()}")
    
    print("✅ Report opened in your default browser!")

if __name__ == "__main__":
    print("📊 Test Report Viewer")
    print("=" * 40)
    
    try:
        open_latest_report()
    except Exception as e:
        print(f"❌ Error opening report: {e}")
        print("💡 Try opening the report manually from the reports/ folder")