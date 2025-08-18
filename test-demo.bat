@echo off
echo ===================================================
echo ContentAI - Demo Test Script
echo ===================================================
echo.
echo This script will check if the application is running and open it in your browser.
echo.

REM Check if frontend is running
echo Checking if frontend server is running...
powershell -Command "try { $response = Invoke-WebRequest -Uri 'http://localhost:3000' -UseBasicParsing -TimeoutSec 5; Write-Output 'Frontend is running!' } catch { Write-Output 'Frontend is not running. Please start the frontend server first.' }"

REM Check if backend is running
echo Checking if backend server is running...
powershell -Command "try { $response = Invoke-WebRequest -Uri 'http://localhost:8000/docs' -UseBasicParsing -TimeoutSec 5; Write-Output 'Backend is running!' } catch { Write-Output 'Backend is not running. Please start the backend server first.' }"

echo.
echo Opening application in your default browser...
start http://localhost:3000

echo.
echo ===================================================
echo Demo Test Instructions
echo ===================================================
echo.
echo 1. You should see the ContentAI dashboard in your browser.
echo 2. Try navigating to different sections using the sidebar:
echo    - Trend Discovery
echo    - Content Analyzer
echo    - Strategy Generator
echo    - Competitor Tracker
echo.
echo 3. Sample interaction to try:
echo    - In Strategy Generator, enter "skincare content for Gen Z" in the input field
echo    - Click "Generate Strategy" to see a mock content strategy
echo.
echo 4. To test the backend API directly, visit:
echo    - http://localhost:8000/docs
echo    - This will open the Swagger UI where you can test all API endpoints
echo.
echo Press any key to exit...
pause >nul
