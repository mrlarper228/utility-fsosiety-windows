@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    call start.bat
)

echo [1/2] Installing PyInstaller...
.venv\Scripts\python.exe -m pip install --upgrade pyinstaller

echo [2/2] Compiling standalone Windows .exe with functions, runtime, and locales...
.venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --onefile --add-data "functions;functions" --add-data "runtime.py;." --add-data "locales.py;." --add-data "api_keys.json;." --hidden-import "functions.app_core" --hidden-import "functions.console_helpers" --hidden-import "functions.tool_nmap_audit" --hidden-import "functions.user_prefs" --hidden-import "functions.ui_buttons" --add-data "aliases.json;." --add-data "user_prefs.json;." --add-data "command_history.json;." --name "fsosiety mod by mr.larper" main.py

if exist "dist\fsosiety mod by mr.larper.exe" (
    copy /Y "dist\fsosiety mod by mr.larper.exe" ".\fsosiety mod by mr.larper.exe" >nul
    echo [OK] Compiled: .\fsosiety mod by mr.larper.exe
) else (
    echo [ERROR] Build failed.
)
endlocal
