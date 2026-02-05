#!/bin/bash

# 🎮 Platformer Game - Quick Setup Script
# Ye script automatically sab kuch install kar dega

echo "🎮 Platformer Game - Installation Script"
echo "========================================"
echo ""

# Check if Python is installed
echo "📌 Checking Python installation..."
if command -v python3 &> /dev/null
then
    PYTHON_CMD=python3
    echo "✅ Python3 found: $(python3 --version)"
elif command -v python &> /dev/null
then
    PYTHON_CMD=python
    echo "✅ Python found: $(python --version)"
else
    echo "❌ Python not found!"
    echo "Please install Python from https://python.org"
    exit 1
fi

echo ""

# Check pip
echo "📌 Checking pip installation..."
if command -v pip3 &> /dev/null
then
    PIP_CMD=pip3
    echo "✅ pip3 found"
elif command -v pip &> /dev/null
then
    PIP_CMD=pip
    echo "✅ pip found"
else
    echo "❌ pip not found!"
    echo "Please install pip"
    exit 1
fi

echo ""

# Install pygame
echo "📌 Installing pygame..."
$PIP_CMD install pygame

echo ""

# Check if installation was successful
if $PYTHON_CMD -c "import pygame" &> /dev/null
then
    echo "✅ Pygame installed successfully!"
    echo ""
    echo "🎮 Ready to play!"
    echo ""
    echo "To run the game, use:"
    echo "  $PYTHON_CMD platformer_game.py"
    echo ""
    read -p "Do you want to start the game now? (y/n): " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]
    then
        $PYTHON_CMD platformer_game.py
    fi
else
    echo "❌ Pygame installation failed!"
    echo "Please try manually: $PIP_CMD install pygame"
    exit 1
fi
