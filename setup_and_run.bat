@echo off
title Cotton Disease Webapp - Gemini AI Integration

echo.
echo ====================================================================
echo    🌿 COTTON DISEASE WEBAPP - GEMINI AI INTEGRATION
echo ====================================================================
echo.

:menu
echo Please choose an option:
echo.
echo [1] 🔍 Check System Status
echo [2] 🛠️  Setup Gemini API Key  
echo [3] 📦 Install Dependencies
echo [4] 🧪 Run Integration Tests
echo [5] 🚀 Start Webapp
echo [6] 📖 View Setup Guide
echo [7] ❌ Exit
echo.
set /p choice="Enter your choice (1-7): "

if "%choice%"=="1" goto check_status
if "%choice%"=="2" goto setup_api
if "%choice%"=="3" goto install_deps
if "%choice%"=="4" goto run_tests
if "%choice%"=="5" goto start_webapp
if "%choice%"=="6" goto view_guide
if "%choice%"=="7" goto exit
echo Invalid choice. Please try again.
goto menu

:check_status
echo.
echo 🔍 Checking system status...
python gemini_setup.py
pause
goto menu

:setup_api
echo.
echo 🛠️  Setting up Gemini API Key...
echo.
echo Please follow these steps:
echo 1. Visit: https://aistudio.google.com/app/apikey
echo 2. Sign in with your Google account
echo 3. Click "Create API Key"
echo 4. Copy the API key
echo.
set /p api_key="Paste your API key here (or press Enter to skip): "

if "%api_key%"=="" (
    echo Skipping API key setup...
) else (
    setx GEMINI_API_KEY "%api_key%"
    echo ✅ API key set successfully!
    echo ⚠️  Please restart this script for changes to take effect.
)
pause
goto menu

:install_deps
echo.
echo 📦 Installing dependencies...
pip install -r requirements.txt
if %errorlevel%==0 (
    echo ✅ Dependencies installed successfully!
) else (
    echo ❌ Failed to install dependencies. Please check your pip installation.
)
pause
goto menu

:run_tests
echo.
echo 🧪 Running integration tests...
python test_gemini_integration.py
pause
goto menu

:start_webapp
echo.
echo 🚀 Starting Cotton Disease Webapp...
echo.
echo The webapp will start on: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
python app.py
pause
goto menu

:view_guide
echo.
echo 📖 Opening setup guide...
if exist "GEMINI_INTEGRATION_GUIDE.md" (
    start notepad "GEMINI_INTEGRATION_GUIDE.md"
) else (
    echo Setup guide not found. Please ensure GEMINI_INTEGRATION_GUIDE.md exists.
)
goto menu

:exit
echo.
echo 👋 Thank you for using Cotton Disease Webapp!
echo Visit us at: http://localhost:5000 (when running)
exit