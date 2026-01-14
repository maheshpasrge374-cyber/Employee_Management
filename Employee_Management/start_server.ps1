# PowerShell script to start Django server with QR code scanning support
# Usage: .\start_server.ps1

# Set the base URL for QR code scanning (change this to your network IP)
# Get your IP using: ipconfig (look for IPv4 Address under your network adapter)
$env:SCAN_BASE_URL = "http://10.37.96.42:8000"

# Start Django server on 0.0.0.0 to allow network access
Write-Host "Starting Django server on 0.0.0.0:8000..." -ForegroundColor Green
Write-Host "QR Code Base URL: $env:SCAN_BASE_URL" -ForegroundColor Yellow
Write-Host "Make sure your firewall allows connections on port 8000" -ForegroundColor Yellow
Write-Host ""

# Activate virtual environment and run server
.\.venv\Scripts\python.exe manage.py runserver 0.0.0.0:8000

