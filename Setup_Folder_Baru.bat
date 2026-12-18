@echo off
chcp 65001 >nul
cls
cd /d "%~dp0"
echo =====================================================
echo    SETUP FOLDER BARU PR.SOCIAL (ISOLASI MANDIRI)
echo =====================================================
echo.
python setup_instance.py
echo.
pause
