import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
import subprocess
import time

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*60)
print("QISHUI MUSIC CONTROL")
print("="*60)

dc = DesktopController(failsafe=True)

# Step 1: Open QiShui (without terminal blocking)
print("\n[1] Opening QiShui Music...")
subprocess.Popen(['start', '', 'C:/Users/QW192/Desktop/汽水音乐.lnk'], shell=True, creationflags=subprocess.CREATE_NO_WINDOW)
time.sleep(5)

# Step 2: Activate window
print("\n[2] Activating window...")
dc.activate_window("汽水")
dc.hotkey('win', 'up')
time.sleep(2)

# Step 3: Click search
print("\n[3] Clicking search box...")
dc.click(400, 70)
time.sleep(0.5)

# Step 4: Type search
print("\n[4] Typing '小和尚与方丈'...")
dc.hotkey('ctrl', 'a')
dc.type_text("小和尚与方丈", interval=0.01)
time.sleep(0.5)
dc.press('enter')
time.sleep(3)

# Step 5: Click first song
print("\n[5] Clicking first song...")
dc.click(600, 380)
time.sleep(1)
dc.click(600, 380, clicks=2)  # Double click to play

print("\n" + "="*60)
print("DONE! Music should be playing.")
print("="*60)
