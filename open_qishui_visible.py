import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
import time
import subprocess
import os

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*50)
print("OPENING QISHUI MUSIC - DESKTOP CONTROL")
print("="*50)

dc = DesktopController(failsafe=True)

# Step 1: Check if already running and kill it
print("\n[Step 1] Checking if QiShui is already running...")
os.system('taskkill /f /im 汽水音乐.exe 2>nul')
os.system('taskkill /f /im soda.exe 2>nul')
time.sleep(1)
print("[OK] Cleaned up")

# Step 2: Open QiShui Music from desktop shortcut
print("\n[Step 2] Opening QiShui Music from desktop shortcut...")
shortcut_path = "C:/Users/QW192/Desktop/汽水音乐.lnk"
if os.path.exists(shortcut_path):
    subprocess.Popen(['cmd', '/c', 'start', '', shortcut_path], shell=True)
    print(f"[OK] Launched from {shortcut_path}")
else:
    # Try to find QiShui executable
    qishui_paths = [
        "C:/Users/QW192/AppData/Local/Programs/soda/汽水音乐.exe",
        "C:/Program Files/汽水音乐/汽水音乐.exe",
        "C:/Program Files (x86)/汽水音乐/汽水音乐.exe"
    ]
    for path in qishui_paths:
        if os.path.exists(path):
            subprocess.Popen([path])
            print(f"[OK] Launched from {path}")
            break

time.sleep(5)  # Wait for app to fully load
print("[OK] QiShui Music should be open now")

# Step 3: Find and activate the window
print("\n[Step 3] Finding and activating QiShui window...")
windows = dc.get_all_windows()
qishui_window = None
for w in windows:
    if '汽水' in w or 'soda' in w.lower() or '音乐' in w:
        qishui_window = w
        print(f"[Found] Window: {w}")
        break

if qishui_window:
    dc.activate_window(qishui_window)
    print(f"[OK] Activated: {qishui_window}")
else:
    print("[Warning] QiShui window not found in list, trying generic activation...")
    dc.activate_window("汽水")

time.sleep(2)

# Step 4: Maximize and bring to front
print("\n[Step 4] Maximizing window...")
dc.hotkey('win', 'up')
time.sleep(1)

# Step 5: Screenshot to verify
print("\n[Step 5] Taking screenshot...")
screenshot = dc.screenshot()
screenshot.save("C:/Users/QW192/.openclaw/workspace/qishui_opened.png")
print("[OK] Screenshot saved to qishui_opened.png")

# Step 6: Get mouse position for user reference
x, y = dc.get_mouse_position()
print(f"\n[Info] Mouse position: ({x}, {y})")

print("\n" + "="*50)
print("QISHUI MUSIC SHOULD BE VISIBLE NOW!")
print("="*50)
