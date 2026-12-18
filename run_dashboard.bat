@echo off
chcp 65001 >nul
title PR.SOCIAL WEB DASHBOARD (NONSTOP)
cd /d "%~dp0"
echo =====================================================
echo    PR.SOCIAL CONTROL CENTER WEB DASHBOARD
echo    URL: http://127.0.0.1:8765
echo =====================================================
echo.
python -u dashboard.py
pause
