@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

set "PY_CMD="
where py >nul 2>nul && set "PY_CMD=py -3"
if not defined PY_CMD (
    where python >nul 2>nul && set "PY_CMD=python"
)

if not defined PY_CMD (
    echo [ERROR] Python 3 not found in PATH!
    pause
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    echo [1/3] Creating virtual environment .venv...
    %PY_CMD% -m venv .venv
)

echo [2/3] Installing dependencies...
.venv\Scripts\python.exe -m pip install --upgrade pip setuptools wheel
.venv\Scripts\python.exe -m pip install -r requirements.txt

echo [3/3] Launching fsosiety mod by mr.larper...
set "PYTHONPATH=%~dp0;%PYTHONPATH%"
.venv\Scripts\python.exe "%~dp0main.py"
if errorlevel 1 (
    echo.
    echo [ERROR] Application exited with an error.
    pause
)
endlocal
