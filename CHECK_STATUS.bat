@echo off
color 0B
title Meter OCR - Status Check

echo ========================================
echo    METER OCR - STATUS CHECK
echo ========================================
echo.

echo Checking server status...
echo.

curl -s http://localhost:8000/health
if %errorlevel% equ 0 (
    echo.
    echo ========================================
    echo [OK] Server is RUNNING!
    echo ========================================
    echo.
    echo Web UI: http://localhost:8000
    echo API Docs: http://localhost:8000/docs
    echo.
    echo Press any key to open Web UI...
    pause >nul
    start http://localhost:8000
) else (
    echo.
    echo ========================================
    echo [ERROR] Server is NOT running!
    echo ========================================
    echo.
    echo To start the server, run:
    echo   python run_local.py
    echo.
    echo Or double-click: START_HERE.bat
    echo.
    pause
)
