@echo off
chcp 65001 >nul
cls
cd /d "%~dp0"
set "BASE_DIR=%~dp0"
if "%BASE_DIR:~-1%"=="\" set "BASE_DIR=%BASE_DIR:~0,-1%"
for %%I in ("%BASE_DIR%") do set "FOLDER_NAME=%%~nxI"
set "SHORTCUT_NAME=PRSocial Control Center (%FOLDER_NAME%)"
if /I "%BASE_DIR%"=="C:\automation1" set "SHORTCUT_NAME=PRSocial Control Center"

echo =====================================================
echo    INSTALLER %SHORTCUT_NAME%
echo    Folder: %BASE_DIR%
echo =====================================================
echo.
echo Memasang shortcut Desktop dan Start Menu...

powershell -NoProfile -Command "$ws = New-Object -ComObject WScript.Shell; $desk = [Environment]::GetFolderPath('Desktop'); $sm = Join-Path ([Environment]::GetFolderPath('Programs')) '%SHORTCUT_NAME%.lnk'; $dlnk = Join-Path $desk '%SHORTCUT_NAME%.lnk'; foreach ($p in @($dlnk, $sm)) { $s = $ws.CreateShortcut($p); $s.TargetPath = 'wscript.exe'; $s.Arguments = '\"%BASE_DIR%\launch_desktop_app.vbs\"'; $s.WorkingDirectory = '%BASE_DIR%'; $s.IconLocation = 'C:\Program Files\Google\Chrome\Application\chrome.exe,0'; $s.Save() }"

echo.
echo [OK] Instalasi selesai!
echo      Shortcut '%SHORTCUT_NAME%' sudah terpasang di Desktop dan Start Menu.
echo      (Catatan: Launcher memakai pythonw.exe agar lolos Windows Smart App Control.)
echo.
pause
