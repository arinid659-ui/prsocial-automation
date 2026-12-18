@echo off
chcp 65001 >nul
cls
cd /d "%~dp0"
echo =====================================================
echo    BUKA SEMUA CHROME FOLDER INI
echo =====================================================
echo.
python -c "import time, prsocial_common as pc; ports = pc.get_instance_ports(); [ (print(f'[SKIP] Port {p} aktif.') if pc.is_port_listening(p) else (pc.auto_start_chrome(p), time.sleep(1.5))) for p in ports ]"
echo.
echo [SELESAI] Semua Chrome untuk folder ini sudah siap!
echo Silakan login PR.Social, Instagram, TikTok, dan X di masing-masing jendela Chrome.
pause
