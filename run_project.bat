@echo off
SETLOCAL EnableDelayedExpansion

echo ==========================================
echo    NexaBot - Project Launcher 🚀
echo ==========================================

:: 1. Check for Python (try 'python' then 'py')
set PYTHON_CMD=python
python --version >nul 2>&1
if !errorlevel! neq 0 (
    set PYTHON_CMD=py
    py --version >nul 2>&1
    if !errorlevel! neq 0 (
        echo [ERROR] Python is not installed or not in PATH.
        pause
        exit /b
    )
)
echo [STATUS] Using !PYTHON_CMD! to run the project.

:: 2. Check for Requirements
echo [STATUS] Checking dependencies...
!PYTHON_CMD! -m pip install -r requirements.txt --quiet

:: 3. Check if Model is trained
if not exist "model\data.pth" (
    echo [STATUS] Model not found. Training it now...
    !PYTHON_CMD! model/train.py
) else (
    echo [STATUS] AI Model found.
)

:: 4. Start Backend in a new window
echo [STATUS] Starting Backend API in a separate window...
start "NexaBot Backend" cmd /k "title NexaBot Backend && !PYTHON_CMD! backend/app.py"

:: 5. Open Alpha Mart in Default Browser
echo [STATUS] Launching Alpha Mart website...
timeout /t 2 >nul
start "" "alpha mart\index.html"

echo ==========================================
echo    System is now LAUNCHED! 
echo    Keep the other window open for AI chat.
echo ==========================================
pause
