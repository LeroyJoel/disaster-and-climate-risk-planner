@echo off
echo ========================================
echo   Fixing Plotly Import Issue
echo   Disaster Climate Risk Planner
echo ========================================
echo.

echo This script will fix the "ModuleNotFoundError: No module named 'plotly'" error
echo.

echo Installing plotly specifically...
pip install plotly>=5.17.0

echo.
echo Installing streamlit specifically...
pip install streamlit>=1.28.0

echo.
echo Installing pandas specifically...
pip install pandas>=2.0.0

echo.
echo Verifying plotly installation...
python -c "import plotly; print('✅ Plotly imported successfully')"

echo.
echo If you still have issues, try running:
echo   python install_dependencies.py
echo.
echo Press any key to exit...
pause >nul
