# made by guyonmarpe on github

an 'undetectable' leeching tool that finds the buttons on your screen, clicks it, then spams **w** 30 times per minute so you dont get kicked for being afk.

## requirements

- python 3.8+ (i use 3.12)
- windows 10/11 (uses pywin32 / makcu for key presses)

you can install the dependencies: 'python -m pip install pyautogui pillow numpy pywin32' or just use run.bat

## how to use it

1. run `run.py`
2. choose a backend at the prompt:
   - `1` / `makcu` — fud
   - `2` / `pywin32` — not ud
3. the script scans the screen every 10 seconds for the ready up button color `#a4ac00`
4. when its found it moves to the pixel, clicks it, then presses **w** 30 times per minute
5. it will repeat until stopped

stop it with **ctrl+c**.

## notes
-ily bbg ayo bro sussy
-the variables are kinda like the watermark 😎
