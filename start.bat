@echo off
echo Starting SentinelAI Frontend...
echo.
cd /d "%~dp0"
where node >nul 2>&1 || (echo Node.js not found. Install from https://nodejs.org && pause && exit)
if not exist node_modules (
    echo Installing dependencies...
    npm install
)
echo.
echo Opening http://localhost:5173
start "" http://localhost:5173
npx vite
pause
