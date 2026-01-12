@echo off
echo ========================================
echo  Multi-Agent Coding Assistant
echo  Starting Web Interface...
echo ========================================
echo.

REM Check if streamlit is installed
python -c "import streamlit" 2>nul
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    echo.
)

echo Launching web interface...
echo The app will open in your browser automatically.
echo.
echo Press Ctrl+C to stop the server.
echo ========================================
echo.

streamlit run app.py

pause
