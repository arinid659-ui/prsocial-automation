@echo off
chcp 65001 >nul
cls
cd /d "%~dp0"
echo =====================================================
echo    JALANKAN SEMUA BOT FOLDER INI
echo =====================================================
echo Pilih script awal (semua otomatis switch IG / TikTok / X):
echo   [1] bot_prsocial.py (Mulai Instagram - Default)
echo   [2] bot_tiktok.py   (Mulai TikTok)
echo   [3] bot_x.py        (Mulai X / Twitter)
echo.
set /p PILIH="Pilih (1/2/3, Enter = 1): "
if "%PILIH%"=="" set PILIH=1

set BOT_SCRIPT=bot_prsocial.py
if "%PILIH%"=="2" set BOT_SCRIPT=bot_tiktok.py
if "%PILIH%"=="3" set BOT_SCRIPT=bot_x.py

for /f "delims=" %%P in ('python -c "import prsocial_common as pc; print(' '.join(map(str, pc.get_instance_ports())))"') do set PORTS_LIST=%%P
echo.
echo [INFO] Menjalankan %BOT_SCRIPT% pada port: %PORTS_LIST%
echo.

for %%P in (%PORTS_LIST%) do (
    start "PORT %%P - %BOT_SCRIPT%" cmd /k "cd /d "%~dp0" && python -u %BOT_SCRIPT% --port %%P"
    timeout /t 2 /nobreak >nul
)

echo [OK] Semua jendela bot untuk folder ini sudah dijalankan!
pause
