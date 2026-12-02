"""Gameplay input tour for lighting review: idle, turn camera across the room, walk, attack.

Mouse turns use SendInput relative moves because the game reads raw mouse deltas, not cursor position.
"""
import ctypes
import time
import pyautogui
import pygetwindow as gw

pyautogui.FAILSAFE = False
MOUSEEVENTF_MOVE = 0x0001


def turn(dx_total, seconds, steps=60):
    for _ in range(steps):
        ctypes.windll.user32.mouse_event(MOUSEEVENTF_MOVE, int(dx_total / steps), 0, 0, 0)
        time.sleep(seconds / steps)


def hold(key, seconds):
    pyautogui.keyDown(key)
    time.sleep(seconds)
    pyautogui.keyUp(key)


wins = [w for w in gw.getAllWindows() if 'SoulsBoss Preview' in w.title or w.title.startswith('SoulsBoss (64-bit')]
if not wins:
    raise SystemExit('game window not found')
w = wins[0]
try:
    w.activate()
except Exception:
    pass
time.sleep(0.3)
pyautogui.click(w.left + w.width // 2, w.top + w.height // 2)
time.sleep(1.0)
print('slow look around')
turn(900, 3.0)
time.sleep(0.6)
turn(900, 3.0)
time.sleep(0.6)
print('jog toward view')
hold('w', 1.8)
print('attack')
pyautogui.click(); time.sleep(1.2)
pyautogui.click(); time.sleep(1.4)
print('turn back and walk')
turn(1800, 3.0)
pyautogui.keyDown('shift'); hold('w', 1.5); pyautogui.keyUp('shift')
time.sleep(1.0)
print('input complete')
