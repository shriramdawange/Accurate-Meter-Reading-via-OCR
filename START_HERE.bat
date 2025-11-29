@echo off
color 0A
title Meter OCR - Startup

echo ========================================
echo    METER OCR - STARTUP SCRIPT
echo ========================================
echo.

REM Check if server is already running
echo [1/3] Checking if server is running...
curl -s http://localhost:8000/health >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Server is already running!
    goto :open_browser
) else (
    echo [INFO] Server not running. Starting now...
)

echo.
echo [2/3] Starting OCR server...
echo Please wait, this may take 10-15 seconds...
echo.

REM Start server in new window
start "Meter OCR Server" cmd /k "python run_local.py"

REM Wait for server to start
echo Waiting for server to initialize...
timeout /t 15 /nobreak >nul

:open_browser
echo.
echo [3/3] Opening web browser...
start http://localhost:8000

echo.
echo ========================================
echo    SERVER IS RUNNING!
echo ========================================
echo.
echo Web UI: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.
echo To stop the server:
echo - Close the "Meter OCR Server" window
echo - Or press Ctrl+C in that window
echo.
echo ========================================
echo.
pause
