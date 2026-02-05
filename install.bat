@echo off
REM 🎮 Platformer Game - Windows Installation Script

echo ========================================
echo 🎮 Platformer Game - Installation Script
echo ========================================
echo.

REM Check if Python is installed
echo 📌 Checking Python installation...
python --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Python found
    set PYTHON_CMD=python
) else (
    echo ❌ Python not found!
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo.

REM Check pip
echo 📌 Checking pip installation...
pip --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ pip found
    set PIP_CMD=pip
) else (
    echo ❌ pip not found!
    echo Please install pip
    pause
    exit /b 1
)

echo.

REM Install pygame
echo 📌 Installing pygame...
%PIP_CMD% install pygame

echo.

REM Check if installation was successful
%PYTHON_CMD% -c "import pygame" >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Pygame installed successfully!
    echo.
    echo 🎮 Ready to play!
    echo.
    echo To run the game, double-click platformer_game.py
    echo Or use: python platformer_game.py
    echo.
    set /p RUN="Do you want to start the game now? (y/n): "
    if /i "%RUN%"=="y" (
        %PYTHON_CMD% platformer_game.py
    )
) else (
    echo ❌ Pygame installation failed!
    echo Please try manually: pip install pygame
    pause
    exit /b 1
)

pause
