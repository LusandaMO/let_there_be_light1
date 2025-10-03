@echo off
echo =======================================
echo SOFTWARE TESTING AUTOMATION SUITE
echo =======================================
echo.
echo Hey there! Welcome to your automation testing project.
echo This script will help you get everything running quickly.
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add to PATH" during installation!
    echo.
    pause
    exit /b 1
)

echo Great! Python is installed.
echo.

REM Ask user what they want to do
echo What would you like to do?
echo.
echo 1. First-time setup (install packages and test everything)
echo 2. Run all tests (the full test suite)
echo 3. Run quick demo (just the basic working tests)
echo 4. View latest test report
echo 5. See project status
echo 6. Exit
echo.

set /p choice="Enter your choice (1-6): "

if "%choice%"=="1" goto setup
if "%choice%"=="2" goto run_tests
if "%choice%"=="3" goto run_demo
if "%choice%"=="4" goto view_report
if "%choice%"=="5" goto project_status
if "%choice%"=="6" goto exit
goto invalid_choice

:setup
echo.
echo ========================================
echo Running first-time setup...
echo ========================================
echo This will install all required packages and test the basic functionality.
echo.
python setup.py
if errorlevel 1 (
    echo.
    echo Setup encountered some issues. Check the messages above.
) else (
    echo.
    echo Setup completed successfully! You're ready to run tests.
)
pause
goto end

:run_tests
echo.
echo ========================================
echo Running the complete test suite...
echo ========================================
echo This includes all tests - basic, forms, and advanced interactions.
echo Note: Some tests might fail due to website changes, that's normal!
echo.
python run_tests.py
echo.
echo Tests completed! Check the reports folder for detailed results.
pause
goto end

:run_demo
echo.
echo ========================================
echo Running quick demo...
echo ========================================
echo This runs just the reliable tests to show you how automation works.
echo.
python project_demo.py
pause
goto end

:view_report
echo.
echo ========================================
echo Opening latest test report...
echo ========================================
python view_report.py
if errorlevel 1 (
    echo.
    echo No reports found. Try running some tests first!
    echo Use option 2 or 3 to generate reports.
)
pause
goto end

:project_status
echo.
echo ========================================
echo Project Status Overview...
echo ========================================
python project_demo.py
pause
goto end

:invalid_choice
echo.
echo Invalid choice. Please enter a number between 1 and 6.
pause
goto end

:exit
echo.
echo Thanks for using the Software Testing Automation Suite!
echo.
echo Quick reminders:
echo - Run tests with: python run_tests.py
echo - View reports with: python view_report.py  
echo - Read README.md for detailed instructions
echo.
echo Happy testing! 🧪
goto end

:end
echo.
echo ========================================