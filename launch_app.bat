@echo off
echo ========================================
echo   Disaster Climate Risk Planner
echo   Streamlit App Launcher
echo ========================================
echo.

echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

echo Checking dependencies...
python -c "import streamlit, plotly, pandas" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

echo.
echo Setting up environment...
if "%GOOGLE_API_KEY%"=="" (
    echo WARNING: GOOGLE_API_KEY not set
    echo AI analysis features will be limited
    echo.
    set /p api_key="Enter your Google API key (or press Enter to continue without): "
    if not "%api_key%"=="" (
        set GOOGLE_API_KEY=%api_key%
        echo API key set for this session
    )
) else (
    echo API key found in environment
)

echo.
echo Launching Streamlit app...
echo The app will open in your default web browser
echo Press Ctrl+C to stop the app
echo.

python run_streamlit.py

echo.
echo App stopped. Press any key to exit...
pause >nul
