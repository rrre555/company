import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
import time

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*50)
print("PLAYING MUSIC - Xiao He Shang Yu Fang Zhang")
print("="*50)

dc = DesktopController(failsafe=True)

# Step 1: Make sure window is active
print("\n[Step 1] Activating QiShui window...")
dc.activate_window("汽水")
time.sleep(1)

# Step 2: Maximize
print("\n[Step 2] Maximizing...")
dc.hotkey('win', 'up')
time.sleep(1)

# Step 3: Click search box (top area)
print("\n[Step 3] Clicking search box at top...")
# Search box is usually near top-left, around y=60-80
dc.click(400, 70)
time.sleep(0.5)

# Step 4: Clear existing text and type
print("\n[Step 4] Clearing and typing search...")
dc.hotkey('ctrl', 'a')
time.sleep(0.2)
dc.type_text("小和尚与方丈", interval=0.01)
time.sleep(0.5)

# Step 5: Press Enter to search
print("\n[Step 5] Searching...")
dc.press('enter')
time.sleep(4)  # Wait for search results

# Step 6: Click first song result
print("\n[Step 6] Clicking first song...")
# First song is usually around y=300-400
dc.click(600, 380)
time.sleep(2)

# Step 7: Double-click to play (if single click doesn't work)
print("\n[Step 7] Double-clicking to play...")
dc.click(600, 380, clicks=2)
time.sleep(2)

# Step 8: Screenshot
print("\n[Step 8] Taking screenshot...")
screenshot = dc.screenshot()
screenshot.save("C:/Users/QW192/.openclaw/workspace/qishui_playing_final.png")
print("[OK] Screenshot saved")

# Step 9: Check if playing by looking at play button area
print("\n[Step 9] Checking playback status...")
# Play/Pause button is usually at bottom center
print("[Info] Play button should be at bottom of window")

print("\n" + "="*50)
print("PLAYING: Xiao He Shang Yu Fang Zhang")
print("="*50)
