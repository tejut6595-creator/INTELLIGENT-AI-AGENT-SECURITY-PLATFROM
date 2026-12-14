@echo off
title SentinelAI Security Platform - Server
color 0B
echo.
echo  =====================================================
echo    SentinelAI - AI Agent Security Platform
echo  =====================================================
echo.

cd /d "%~dp0"

echo  Starting security platform server...
echo  Browser will open automatically in 3 seconds.
echo.
echo  [!] KEEP THIS WINDOW OPEN while using SentinelAI
echo  [!] Close this window to stop the server
echo.

rem Open browser after short delay
start "" /b cmd /c "timeout /t 3 /nobreak >nul & start http://localhost:5173"

rem Serve the built platform
node_modules\.bin\vite.cmd preview --port 5173 --host

echo.
echo  Server stopped. Press any key to close...
pause >nul
