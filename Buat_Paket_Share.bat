@echo off
chcp 65001 >nul
cls
echo =====================================================
echo    MEMBUAT PAKET ZIP SIAP-SHARE (TANPA DATA PRIBADI)
echo =====================================================
echo.
cd /d "%~dp0"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0Buat_Paket_Share.ps1"
echo.
pause
