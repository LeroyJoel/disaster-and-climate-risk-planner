@echo off
echo ========================================
echo   Advanced Plotly Fix
echo   Disaster Climate Risk Planner
echo ========================================
echo.

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ❌ Python not found in PATH
    echo Please ensure Python is installed and added to PATH
    pause
    exit /b 1
)

echo.
echo Checking pip installation...
python -m pip --version
if errorlevel 1 (
    echo ❌ pip not found
    echo Installing pip...
    python -m ensurepip --upgrade
)

echo.
echo Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Uninstalling existing plotly (if any)...
python -m pip uninstall plotly -y

echo.
echo Installing plotly with specific version...
python -m pip install plotly==5.17.0

echo.
echo Installing streamlit with specific version...
python -m pip install streamlit==1.28.0

echo.
echo Installing pandas with specific version...
python -m pip install pandas==2.0.0

echo.
echo Installing other required packages...
python -m pip install pillow streamlit-option-menu streamlit-ace

echo.
echo Verifying plotly installation...
python -c "import plotly; print('✅ Plotly imported successfully')"
if errorlevel 1 (
    echo ❌ Plotly still not working
    echo.
    echo Trying alternative installation method...
    python -m pip install --force-reinstall plotly
    python -c "import plotly; print('✅ Plotly imported successfully after force reinstall')"
)

echo.
echo Checking all required packages...
python -c "import streamlit, plotly, pandas, PIL; print('✅ All packages imported successfully')"

echo.
echo If you still have issues, try:
echo 1. Restart your command prompt/PowerShell
echo 2. Run: python install_dependencies.py
echo 3. Check if you have multiple Python installations
echo.
echo Press any key to exit...
pause >nul
