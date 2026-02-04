@echo off
REM Start Frontend Server

cd /d "%~dp0.."
cd frontend

echo.
echo ========================================
echo Starting Jarvis Frontend
echo ========================================
echo.
echo Frontend will open on http://localhost:5173
echo Press Ctrl+C to stop
echo.

npm run dev

if errorlevel 1 (
    echo.
    echo ERROR: Failed to start frontend
    pause
    exit /b 1
)
