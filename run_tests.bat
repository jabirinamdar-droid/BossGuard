@echo off
title BossGuard - Engine Verification Suite
color 0a
echo =====================================================================
echo                BOSSGUARD ENGINE VERIFICATION SUITE
echo =====================================================================
echo.
cd /d "%~dp0"
call .venv\Scripts\activate.bat
python verify_engine.py
echo.
pause
