@echo off
REM B2B Data Fusion Engine - Windows Startup Script

echo.
echo ========================================
echo  B2B Data Fusion Engine - Startup
echo ========================================
echo.

REM Check if we're in the right directory
if not exist "backend" (
    echo Error: backend folder not found!
    echo Please run this script from the Datafusion directory
    pause
    exit /b 1
)

if not exist "frontend" (
    echo Error: frontend folder not found!
    echo Please run this script from the Datafusion directory
    pause
    exit /b 1
)

REM Start Backend
echo [1/2] Starting Backend (FastAPI on port 8000)...
start cmd /k "cd backend && python main.py"
timeout /t 3 /nobreak

REM Start Frontend
echo [2/2] Starting Frontend (React on port 3000)...
start cmd /k "cd frontend && npm run dev"

echo.
echo ========================================
echo  Services Starting...
echo ========================================
echo.
echo Backend:  http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Press any key to open frontend in browser...
pause

start http://localhost:3000
