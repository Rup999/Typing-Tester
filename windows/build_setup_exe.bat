@echo off
title Typing Tester - Build 8K High-DPI EXE and Setup.exe
echo ========================================================
echo   Typing Tester: 8K High-DPI EXE + Setup.exe Builder
echo ========================================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not added to PATH.
    echo 1. Download Python from: https://www.python.org/downloads/
    echo 2. Check "Add python.exe to PATH" during installation.
    echo 3. Run this script again.
    pause
    exit /b 1
)

echo [1/3] Installing/updating PyInstaller and pypdf (for PDF imports)...
python -m pip install --upgrade pyinstaller pypdf
if errorlevel 1 (
    echo [ERROR] Failed to install packages. Check your internet connection.
    pause
    exit /b 1
)

echo [2/3] Compiling 8K High-DPI Typing_Tester.exe...
python -m PyInstaller --noconfirm --onefile --windowed ^
    --icon="typing_tester.ico" ^
    --manifest="typing_tester.manifest" ^
    --add-data "passages.json;." ^
    --add-data "typing_tester.ico;." ^
    --name "Typing_Tester" ^
    typing_app.py

if errorlevel 1 (
    echo [ERROR] Failed to build Typing_Tester.exe.
    pause
    exit /b 1
)

echo.
echo [SUCCESS] Standalone app built: dist\Typing_Tester.exe
echo.

echo [3/3] Checking for Inno Setup 6 to build Typing_Tester_Setup.exe...
set "ISCC="
if exist "%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" set "ISCC=%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe"
if exist "%ProgramFiles%\Inno Setup 6\ISCC.exe" set "ISCC=%ProgramFiles%\Inno Setup 6\ISCC.exe"
if exist "%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe" set "ISCC=%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe"

if "%ISCC%"=="" (
    echo [INFO] Inno Setup 6 not found in default paths.
    echo Creating Desktop shortcut for Typing_Tester.exe...
    powershell -NoProfile -Command "$s=(New-Object -COM WScript.Shell).CreateShortcut([Environment]::GetFolderPath('Desktop') + '\Typing Tester.lnk'); $s.TargetPath='%~dp0dist\Typing_Tester.exe'; $s.WorkingDirectory='%~dp0dist'; $s.IconLocation='%~dp0typing_tester.ico'; $s.Save()"
    echo.
    echo To create Typing_Tester_Setup.exe:
    echo   Double-click Typing_Tester_Installer.iss and press Ctrl+F9 in Inno Setup Compiler!
    pause
    exit /b 0
)

echo Building Typing_Tester_Setup.exe with Inno Setup...
"%ISCC%" "Typing_Tester_Installer.iss"
if errorlevel 1 (
    echo [ERROR] Inno Setup failed to compile Typing_Tester_Setup.exe.
    pause
    exit /b 1
)

echo.
echo ========================================================
echo   ALL DONE!
echo   Standalone App : dist\Typing_Tester.exe
echo   Setup Installer: installer_output\Typing_Tester_Setup.exe
echo ========================================================
pause
