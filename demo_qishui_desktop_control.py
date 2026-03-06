import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
import time
import subprocess

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*50)
print("DESKTOP CONTROL DEMO: QiShui Music")
print("="*50)

dc = DesktopController(failsafe=True)

# Step 1: Open QiShui Music
print("\n[Step 1] Opening QiShui Music...")
subprocess.Popen(['start', '', 'C:/Users/QW192/Desktop/汽水音乐.lnk'], shell=True)
time.sleep(3)
print("[OK] QiShui Music opened")

# Step 2: Activate window
print("\n[Step 2] Activating QiShui Music window...")
dc.activate_window("汽水音乐")
time.sleep(1)
print("[OK] Window activated")

# Step 3: Maximize window
print("\n[Step 3] Maximizing window...")
dc.hotkey('win', 'up')
time.sleep(1)
print("[OK] Window maximized")

# Step 4: Click search box
print("\n[Step 4] Clicking search box...")
dc.click(400, 64)
time.sleep(0.5)
print("[OK] Search box clicked")

# Step 5: Clear and type
print("\n[Step 5] Typing search query...")
dc.hotkey('ctrl', 'a')
time.sleep(0.2)
dc.type_text("小和尚与方丈", interval=0.01)
time.sleep(0.5)
print("[OK] Search text entered")

# Step 6: Press Enter
print("\n[Step 6] Searching...")
dc.press('enter')
time.sleep(3)
print("[OK] Search completed")

# Step 7: Click first result
print("\n[Step 7] Clicking first song...")
dc.click(600, 350)
time.sleep(2)
print("[OK] Song selected")

# Step 8: Screenshot
print("\n[Step 8] Taking screenshot...")
screenshot = dc.screenshot()
screenshot.save("C:/Users/QW192/.openclaw/workspace/qishui_playing.png")
print("[OK] Screenshot saved")

print("\n" + "="*50)
print("DONE! Now playing: Xiao He Shang Yu Fang Zhang")
print("="*50)
