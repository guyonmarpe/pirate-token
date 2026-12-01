@echo off
cd /d "%~dp0"
python -m pip install --quiet pyautogui pillow numpy pywin32 makcu
pause