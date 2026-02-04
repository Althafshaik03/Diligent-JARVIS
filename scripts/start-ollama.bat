@echo off
REM Start Ollama Server

cd /d "%~dp0.."

echo.
echo ========================================
echo Starting Ollama Server
echo ========================================
echo.
echo Ollama should start automatically.
echo If it doesn't appear, make sure Ollama is installed:
echo https://ollama.ai
echo.
echo Waiting for Ollama to start...
echo.

ollama serve

if errorlevel 1 (
    echo.
    echo ERROR: Ollama not found or failed to start
    echo Please download and install from: https://ollama.ai
    echo.
    pause
    exit /b 1
)
