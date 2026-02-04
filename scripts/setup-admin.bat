@echo off
REM Jarvis Setup Script for Windows - Run as Administrator

cd /d "%~dp0.."

echo.
echo ========================================
echo Jarvis AI Assistant - Setup
echo ========================================
echo.

REM Check if running as admin
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo WARNING: This script should be run as Administrator
    echo Right-click and select "Run as Administrator"
    echo.
    pause
    exit /b 1
)

echo Step 1: Setting PowerShell Execution Policy...
powershell -Command "Set-ExecutionPolicy RemoteSigned -Scope CurrentUser -Force" >nul
echo [OK] Execution policy updated

echo.
echo Step 2: Creating Python Virtual Environment...
cd backend
python -m venv venv
echo [OK] Virtual environment created

echo.
echo Step 3: Installing Backend Dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install backend dependencies
    pause
    exit /b 1
)
echo [OK] Backend dependencies installed

cd ..

echo.
echo Step 4: Installing Frontend Dependencies...
cd frontend
call npm install
if errorlevel 1 (
    echo [ERROR] Failed to install frontend dependencies
    pause
    exit /b 1
)
echo [OK] Frontend dependencies installed

cd ..

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo IMPORTANT: Before running Jarvis:
echo 1. Download and install Ollama from: https://ollama.ai
echo 2. After installing Ollama, run: ollama pull llama2
echo 3. Then start Ollama: ollama serve
echo.
echo To run Jarvis, open 3 separate Command Prompts:
echo.
echo Option 1 - Use batch scripts (easiest):
echo   start scripts\start-ollama.bat
echo   start scripts\start-backend.bat
echo   start scripts\start-frontend.bat
echo.
echo Option 2 - Manual commands:
echo Terminal 1: ollama serve
echo Terminal 2: cd backend ^&^& venv\Scripts\activate.bat ^&^& python -m uvicorn app.main:app --reload
echo Terminal 3: cd frontend ^&^& npm run dev
echo.
echo Then open http://localhost:5173 in your browser
echo.
pause
