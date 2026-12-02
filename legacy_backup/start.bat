@echo off
setlocal EnableExtensions
title fsosiety mod by mr.larper
cd /d "%~dp0"

set "PYTHON_CMD="
for %%V in (3.15 3.14 3.13) do (
    py -%%V --version >nul 2>nul
    if not errorlevel 1 (
        set "PYTHON_CMD=py -%%V"
        goto :python_found
    )
)

where python >nul 2>nul
if not errorlevel 1 (
    python -c "import sys; raise SystemExit(0 if sys.version_info[:2] in ((3,15),(3,14),(3,13)) else 1)" >nul 2>nul
    if not errorlevel 1 set "PYTHON_CMD=python"
)

if not defined PYTHON_CMD (
    echo [ERROR] Python 3.13, 3.14 or 3.15 was not found.
    echo Install one of these 64-bit Python versions, then run this file again.
    echo The installer will automatically select the newest supported version.
    pause
    exit /b 1
)

:python_found
echo Using:
%PYTHON_CMD% --version
if errorlevel 1 goto :error

if not exist ".venv\Scripts\python.exe" (
    echo [1/4] Creating virtual environment...
    %PYTHON_CMD% -m venv .venv
    if errorlevel 1 goto :error
)

echo [2/4] Updating pip build tools...
".venv\Scripts\python.exe" -m pip install --upgrade pip setuptools wheel
if errorlevel 1 goto :error

echo [3/4] Installing application dependencies...
".venv\Scripts\python.exe" -m pip uninstall -y pygame pygame-ce >nul 2>nul
".venv\Scripts\python.exe" -m pip install --only-binary=pygame-ce -r requirements.txt
if errorlevel 1 goto :error

echo [4/4] Starting fsosiety mod by mr.larper...
".venv\Scripts\python.exe" "fsosiety_mod_by_mr_larper.py"
if errorlevel 1 goto :error
exit /b 0

:error
echo.
echo [ERROR] Setup or launch failed. Please photograph the full message above.
pause
exit /b 1
