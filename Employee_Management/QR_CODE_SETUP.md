# QR Code Setup Guide

## Quick Start

### Method 1: Using Startup Script (Recommended)

1. **Find your network IP address:**
   ```powershell
   ipconfig
   ```
   Look for "IPv4 Address" under your active network adapter (e.g., 10.37.96.42)

2. **Edit the startup script:**
   - Open `start_server.ps1` (PowerShell) or `start_server.bat` (Command Prompt)
   - Update the IP address in `SCAN_BASE_URL`:
     ```powershell
     $env:SCAN_BASE_URL = "http://10.37.96.42:8000"
     ```

3. **Run the startup script:**
   ```powershell
   .\start_server.ps1
   ```
   or
   ```cmd
   start_server.bat
   ```

### Method 2: Manual Setup

1. **Set environment variable:**
   ```powershell
   $env:SCAN_BASE_URL = "http://10.37.96.42:8000"
   ```

2. **Start server:**
   ```powershell
   .\.venv\Scripts\python.exe manage.py runserver 0.0.0.0:8000
   ```

## Important Notes

1. **Server Binding:** Always use `0.0.0.0:8000` (not `127.0.0.1:8000`) to allow network access

2. **Firewall:** Make sure Windows Firewall allows inbound connections on port 8000
   - Open Windows Defender Firewall
   - Add inbound rule for port 8000 (TCP)

3. **Network:** Your mobile device must be on the same WiFi network as your computer

4. **Regenerate QR Codes:** After setting `SCAN_BASE_URL`, regenerate all QR codes for employees

5. **IP Address Changes:** If your IP address changes (e.g., different network), update `SCAN_BASE_URL` and regenerate QR codes

## Troubleshooting

- **Can't access from mobile:** Check firewall settings and ensure both devices are on same network
- **Wrong IP in QR code:** Make sure `SCAN_BASE_URL` is set before generating QR codes
- **Connection refused:** Verify server is running on `0.0.0.0:8000` (not `127.0.0.1`)

