import time
import pyautogui
import pygetwindow as gw

pyautogui.FAILSAFE=False
wins=[w for w in gw.getAllWindows() if ('SoulsBoss Preview' in w.title or w.title.startswith('SoulsBoss (64-bit'))]
if not wins:
    raise SystemExit('PIE window not found')
w=wins[0]
try:
    w.activate()
except Exception:
    pass
time.sleep(.25)
try:
    w.moveTo(80,40)
    # Standalone window is already sized for a 1600x900 render surface.
except Exception as e:
    print('resize failed',e)
time.sleep(.5)
# Click once to capture mouse/game focus.
pyautogui.click(w.left+w.width//2,w.top+w.height//2)
time.sleep(.7)
print('idle done; jog forward')
pyautogui.keyDown('w'); time.sleep(2.0); pyautogui.keyUp('w')
time.sleep(.25)
print('walk forward')
pyautogui.keyDown('shift'); pyautogui.keyDown('w'); time.sleep(1.35); pyautogui.keyUp('w'); pyautogui.keyUp('shift')
time.sleep(.25)
print('strafe left/right/back')
pyautogui.keyDown('a'); time.sleep(.85); pyautogui.keyUp('a')
time.sleep(.15)
pyautogui.keyDown('d'); time.sleep(.85); pyautogui.keyUp('d')
time.sleep(.15)
pyautogui.keyDown('s'); time.sleep(.8); pyautogui.keyUp('s')
time.sleep(.4)
print('attack chain')
pyautogui.click()
time.sleep(1.25)
pyautogui.click()
time.sleep(1.2)
pyautogui.click()
time.sleep(2.25)
print('input complete')
