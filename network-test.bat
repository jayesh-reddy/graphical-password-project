@echo off
echo Network Troubleshooting for Graphical Password System
echo ====================================================

echo.
echo 1. Checking IP Address...
ipconfig | findstr "IPv4"

echo.
echo 2. Checking if Django server is running...
netstat -an | findstr :8000

echo.
echo 3. Testing local connection...
ping -n 2 127.0.0.1

echo.
echo 4. Testing network connection...
ping -n 2 10.114.38.153

echo.
echo 5. Checking Windows Firewall rules...
netsh advfirewall firewall show rule name="Python" | findstr "Enabled"

echo.
echo ====================================================
echo Access URLs:
echo Local: http://127.0.0.1:8000
echo Network: http://10.114.38.153:8000
echo ====================================================
echo.
pause
