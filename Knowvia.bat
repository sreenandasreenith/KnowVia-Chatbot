@echo off
title Knowvia
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
    echo Python was not found. Install it from python.org and tick "Add Python to PATH".
    pause
    exit /b
)

python -c "import streamlit" >nul 2>nul
if errorlevel 1 (
    echo Installing Streamlit, this only happens once...
    python -m pip install streamlit
)

echo Starting Knowvia. Keep this window open while you use it.
python -m streamlit run app.py
pause
