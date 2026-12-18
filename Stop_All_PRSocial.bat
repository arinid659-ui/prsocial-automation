@echo off
chcp 65001 >nul
cd /d "%~dp0"
set "BASE_DIR=%~dp0"
if "%BASE_DIR:~-1%"=="\" set "BASE_DIR=%BASE_DIR:~0,-1%"
echo =====================================================
echo    MENGHENTIKAN PROSES DASHBOARD & BOT FOLDER INI
echo    Folder: %BASE_DIR%
echo =====================================================
echo.
powershell -NoProfile -Command "$base = '%BASE_DIR%'.ToLower(); Get-CimInstance Win32_Process -Filter \"Name='python.exe' OR Name='pythonw.exe'\" | Where-Object { $_.CommandLine -and $_.CommandLine.ToLower().Contains($base) -and ($_.CommandLine -match 'dashboard\.py|bot_prsocial\.py|bot_tiktok\.py|bot_x\.py') } | ForEach-Object { Write-Host ('Menghentikan PID ' + $_.ProcessId + ' -> ' + $_.CommandLine); Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
echo.
echo [OK] Semua proses dashboard & bot milik folder ini sudah dihentikan.
pause
