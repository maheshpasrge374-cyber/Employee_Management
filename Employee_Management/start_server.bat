@echo off
REM Batch script to start Django server with QR code scanning support
REM Usage: start_server.bat

REM Set the base URL for QR code scanning (change this to your network IP)
REM Get your IP using: ipconfig (look for IPv4 Address under your network adapter)
set SCAN_BASE_URL=http://10.37.96.42:8000

REM Start Django server on 0.0.0.0 to allow network access
echo Starting Django server on 0.0.0.0:8000...
echo QR Code Base URL: %SCAN_BASE_URL%
echo Make sure your firewall allows connections on port 8000
echo.

REM Activate virtual environment and run server
.\.venv\Scripts\python.exe manage.py runserver 0.0.0.0:8000

