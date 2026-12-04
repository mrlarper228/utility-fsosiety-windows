@echo off
chcp 65001 >nul
setlocal EnableExtensions
cd /d "%~dp0"

set "PY_CMD="
for %%V in (3.15 3.14 3.13 3.12 3.11 3.10) do (
    py -%%V --version >nul 2>nul
    if not errorlevel 1 (
        set "PY_CMD=py -%%V"
        goto :found_py
    )
)
where py >nul 2>nul && set "PY_CMD=py -3"
if not defined PY_CMD (
    where python >nul 2>nul && set "PY_CMD=python"
)

if not defined PY_CMD (
    echo [ERROR] Python 3 not found in PATH!
    echo Install Python 3 from https://www.python.org/downloads/windows/ and check "Add python.exe to PATH".
    pause
    exit /b 1
)

:found_py
echo [INFO] Using:
%PY_CMD% --version

if not exist ".venv\Scripts\python.exe" (
    echo [1/4] Creating virtual environment .venv...
    %PY_CMD% -m venv .venv
    if errorlevel 1 (
        echo [ERROR] Failed to create .venv
        pause
        exit /b 1
    )
)

echo [2/4] Upgrading pip, setuptools, wheel...
".venv\Scripts\python.exe" -m pip install --upgrade pip setuptools wheel
if errorlevel 1 (
    echo [ERROR] Failed to upgrade pip tools
    pause
    exit /b 1
)

echo [3/4] Installing all dependencies from requirements.txt...
".venv\Scripts\python.exe" -m pip install --only-binary=pygame-ce -r requirements.txt
if errorlevel 1 (
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install dependencies
        pause
        exit /b 1
    )
)

echo [4/4] Launching fsosiety mod by mr.larper...
set "PYTHONPATH=%~dp0;%PYTHONPATH%"
".venv\Scripts\python.exe" "%~dp0main.py"
if errorlevel 1 (
    echo.
    echo [ERROR] Application exited with an error.
    pause
    exit /b 1
)
exit /b 0
