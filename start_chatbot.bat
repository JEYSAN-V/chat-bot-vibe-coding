@echo off
echo 🤖 Starting ChatBot Setup...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

REM Run the setup script
python setup.py

REM Keep the window open
echo.
echo Press any key to exit...
pause >nul
