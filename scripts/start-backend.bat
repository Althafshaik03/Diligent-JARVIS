@echo off
REM Start Backend Server

cd /d "%~dp0.."
cd backend

echo.
echo ========================================
echo Starting Jarvis Backend
echo ========================================
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    echo Please run scripts\setup-admin.bat first
    pause
    exit /b 1
)

echo Backend server starting on http://localhost:8000
echo Press Ctrl+C to stop
echo.

python -m uvicorn app.main:app --reload

if errorlevel 1 (
    echo.
    echo ERROR: Failed to start backend
    pause
    exit /b 1
)
