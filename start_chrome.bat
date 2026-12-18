@echo off
chcp 65001 >nul
cd /d "%~dp0"
set "PORT=%~1"
if "%PORT%"=="" (
    for /f %%P in ('python -c "import prsocial_common as pc; print(pc.get_instance_ports()[0])"') do set "PORT=%%P"
)
echo ====================================================
echo Menjalankan Google Chrome Remote Debugging Port %PORT%
echo ====================================================
python -c "import sys, prsocial_common as pc; ok = pc.auto_start_chrome(int('%PORT%')); sys.exit(0 if ok else 1)"
