#!/usr/bin/env bash
set -euo pipefail

# Build a standalone macOS app bundle for the countdown using PyInstaller.
python3 -m pip install --upgrade pip
python3 -m pip install pyinstaller
pyinstaller main.py --name "FriedaCounter" --windowed --noconfirm

echo "macOS app bundle created at dist/FriedaCounter.app"
