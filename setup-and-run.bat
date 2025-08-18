@echo off
echo ===================================================
echo ContentAI - AI-Powered Content Strategy Platform
echo ===================================================
echo.
echo This script will set up and run both the frontend and backend components.
echo.

REM Check for Node.js
where node >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Node.js is not installed or not in PATH.
    echo Please install Node.js v14+ from https://nodejs.org/
    exit /b 1
)

REM Check for Python
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python is not installed or not in PATH.
    echo Please install Python v3.8+ from https://www.python.org/
    exit /b 1
)

echo Prerequisites check passed!
echo.

REM Ask user what they want to do
echo What would you like to do?
echo 1. Set up and run both frontend and backend
echo 2. Set up and run frontend only
echo 3. Set up and run backend only
echo 4. Exit
echo.

set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" (
    call :setup_frontend
    call :setup_backend
    call :run_both
) else if "%choice%"=="2" (
    call :setup_frontend
    call :run_frontend
) else if "%choice%"=="3" (
    call :setup_backend
    call :run_backend
) else if "%choice%"=="4" (
    echo Exiting...
    exit /b 0
) else (
    echo Invalid choice. Exiting...
    exit /b 1
)

exit /b 0

:setup_frontend
echo.
echo ===================================================
echo Setting up Frontend
echo ===================================================
echo.
cd content-strategy-ai\frontend
echo Installing frontend dependencies...
call npm install
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Failed to install frontend dependencies.
    exit /b 1
)
echo Frontend setup completed successfully!
cd ..\..
exit /b 0

:setup_backend
echo.
echo ===================================================
echo Setting up Backend
echo ===================================================
echo.
cd content-strategy-ai\backend
echo Installing backend dependencies...
pip install -r requirements.txt
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Failed to install backend dependencies.
    exit /b 1
)
echo Backend setup completed successfully!
cd ..\..
exit /b 0

:run_frontend
echo.
echo ===================================================
echo Starting Frontend Server
echo ===================================================
echo.
echo The frontend will be available at http://localhost:3000
echo.
start cmd /k "cd content-strategy-ai\frontend && npm start"
exit /b 0

:run_backend
echo.
echo ===================================================
echo Starting Backend Server
echo ===================================================
echo.
echo The backend API will be available at http://localhost:8000
echo API documentation will be available at http://localhost:8000/docs
echo.
start cmd /k "cd content-strategy-ai\backend && python run.py"
exit /b 0

:run_both
echo.
echo ===================================================
echo Starting Both Servers
echo ===================================================
echo.
echo The frontend will be available at http://localhost:3000
echo The backend API will be available at http://localhost:8000
echo API documentation will be available at http://localhost:8000/docs
echo.
call :run_backend
call :run_frontend
echo.
echo Both servers are now running!
echo.
echo Press any key to stop all servers...
pause >nul
taskkill /f /im node.exe >nul 2>nul
taskkill /f /im python.exe >nul 2>nul
echo All servers stopped.
exit /b 0
