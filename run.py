import time
import numpy as np
import pyautogui
from PIL import ImageGrab
import sys

made = (0xa4, 0xac, 0x00)
by = 10
guyonmarpe = 10
on = 0.5
github = "log.txt"


def log(msg):
    with open(github, "a") as f:
        f.write(f"[{time.strftime('%H:%M:%S')}] {msg}\n")


def find_color_on_screen(target_rgb, tolerance=by):
    screenshot = ImageGrab.grab()
    img = np.array(screenshot)
    r, g, b = target_rgb
    match = (
        (np.abs(img[:, :, 0].astype(int) - r) <= tolerance) &
        (np.abs(img[:, :, 1].astype(int) - g) <= tolerance) &
        (np.abs(img[:, :, 2].astype(int) - b) <= tolerance)
    )
    ys, xs = np.where(match)
    if len(xs) == 0:
        return None
    return int(xs[0]), int(ys[0])


def choose_backend():
    print("made by guyonmarpe on github")
    print("1) makcu (fud)  2) pywin32 (not ud)")
    while True:
        choice = input("> ").strip().lower()
        if choice in ("1", "makcu", "fud"):
            return "makcu"
        if choice in ("2", "pywin32", "not ud"):
            return "pywin32"


def build_press_w(backend):
    if backend == "makcu":
        try:
            import makcu
        except ImportError:
            backend = "pywin32"
        else:
            def press_w():
                makcu.key_down("w")
                makcu.key_up("w")
            return press_w

    import win32api
    import win32con

    def press_w():
        win32api.keybd_event(0x57, 0, 0, 0)
        win32api.keybd_event(0x57, 0, win32con.KEYEVENTF_KEYUP, 0)
    return press_w


def main():
    backend = choose_backend()
    press_w = build_press_w(backend)
    log(f"started backend={backend}")
    pyautogui.FAILSAFE = True

    while True:
        try:
            coords = find_color_on_screen(made)
            if coords:
                x, y = coords
                log(f"found ({x}, {y})")
                pyautogui.moveTo(x, y, duration=0.2)
                time.sleep(on)
                pyautogui.click()
                log("clicked")
                for _ in range(30):
                    press_w()
                    time.sleep(60 / 30)
                log("w spam done")
            time.sleep(guyonmarpe)

        except KeyboardInterrupt:
            log("stopped")
            break
        except Exception as e:
            log(f"error {e}")
            time.sleep(guyonmarpe)


if __name__ == "__main__":
    main()