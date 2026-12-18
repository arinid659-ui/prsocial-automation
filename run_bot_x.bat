@echo off
chcp 65001 >nul
cls
echo =====================================================
echo    BOT PR.SOCIAL - X (TWITTER) FOLLOW TASK
echo    Menggunakan Chrome Desktop Lokal (port 9222)
echo =====================================================
echo.
echo [INFO] Menjalankan bot_x.py ...
echo [INFO] Tekan Ctrl+C untuk menghentikan bot.
echo.
cd /d "%~dp0"
python -u bot_x.py %*
echo.
echo [SELESAI] Bot telah berhenti.
pause
