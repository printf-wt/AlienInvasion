@echo off
setlocal

cd /d "%~dp0"
set "PYTHON_EXE=E:\mamba\envs\kw\python.exe"

echo Building AlienInvasion.exe...
echo Project dir: %cd%
echo.

if not exist "%PYTHON_EXE%" (
    echo ERROR: kw environment Python was not found:
    echo     %PYTHON_EXE%
    pause
    exit /b 1
)

"%PYTHON_EXE%" --version
if errorlevel 1 (
    echo.
    echo ERROR: Failed to run kw environment Python.
    pause
    exit /b 1
)

"%PYTHON_EXE%" -m PyInstaller --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: PyInstaller is not installed in the kw environment.
    echo Run this command first after activating kw:
    echo     "%PYTHON_EXE%" -m pip install pyinstaller
    echo.
    pause
    exit /b 1
)

"%PYTHON_EXE%" -m PyInstaller ^
  --name AlienInvasion ^
  --windowed ^
  --clean ^
  --noconfirm ^
  --workpath build_work ^
  --add-data "README.md;." ^
  alien_invasion.py

if errorlevel 1 (
    echo.
    echo ERROR: Build failed. Please check the messages above.
    pause
    exit /b 1
)

echo.
echo Build complete:
echo     dist\AlienInvasion\AlienInvasion.exe
echo.
pause
