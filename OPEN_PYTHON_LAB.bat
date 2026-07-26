@echo off
setlocal

rem Launch Python Lab from this repository, regardless of the current folder.
cd /d "%~dp0"

where uv >nul 2>&1
if errorlevel 1 (
    echo.
    echo Python Lab needs uv, but uv was not found on PATH.
    echo Install uv from https://docs.astral.sh/uv/ and run this file again.
    echo.
    pause
    exit /b 1
)

echo Preparing the Python Lab environment...
uv sync
if errorlevel 1 (
    echo.
    echo The environment could not be prepared.
    echo Review the message above, then try again.
    echo.
    pause
    exit /b 1
)

echo Starting JupyterLab. Close JupyterLab or press Ctrl+C here to stop it.
uv run jupyter lab

echo.
echo JupyterLab has stopped.
pause
