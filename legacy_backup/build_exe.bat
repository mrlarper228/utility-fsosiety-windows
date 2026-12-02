@echo off
setlocal
title Build fsosiety mod by mr.larper EXE
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo Run start.bat first to install the app dependencies.
    pause
    exit /b 1
)

".venv\Scripts\python.exe" -m pip install --upgrade pip setuptools wheel
if errorlevel 1 goto :error
".venv\Scripts\python.exe" -m pip install pyinstaller
if errorlevel 1 goto :error

".venv\Scripts\python.exe" -m PyInstaller --noconfirm --clean --onefile --windowed --name "fsosiety mod by mr.larper" "fsosiety_mod_by_mr_larper.py"
if errorlevel 1 goto :error

copy /Y "dist\fsosiety mod by mr.larper.exe" "fsosiety mod by mr.larper.exe" >nul
if errorlevel 1 goto :error

echo.
echo Build complete: fsosiety mod by mr.larper.exe
pause
exit /b 0

:error
echo.
echo [ERROR] EXE build failed. Read the message above.
pause
exit /b 1
