@echo off
title BossGuard - Threat Analysis Console
color 0b
echo =====================================================================
echo                BOSSGUARD THREAT ANALYSIS CONSOLE
echo      Educational Defensive Cybersecurity Prototype (Zero-Execution)
echo =====================================================================
echo.
echo [*] Initializing Python Virtual Environment...
cd /d "%~dp0"
if not exist ".venv\Scripts\activate.bat" (
    echo [ERROR] Virtual environment not found. Please create .venv first.
    pause
    exit /b 1
)

call .venv\Scripts\activate.bat
echo [*] Virtual Environment Active: %VIRTUAL_ENV%
echo [*] Starting Streamlit SOC Interface on http://localhost:8501 ...
echo [*] Press Ctrl+C in this window to stop the console.
echo.
streamlit run app.py
pause
