import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
import time

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*60)
print("PLAY BUTTON CLICK - QISHUI IS NOW RUNNING")
print("="*60)

dc = DesktopController(failsafe=True)

# Wait for app to fully load
time.sleep(3)

# Try to find and activate QiShui window
print("\n[Step 1] Finding QiShui window...")
windows = dc.get_all_windows()
for w in windows:
    if '汽水' in w or 'soda' in w.lower() or '音乐' in w or 'QiShui' in w:
        print(f"  [FOUND] {w}")
        try:
            dc.activate_window(w)
            print(f"  [ACTIVATED]")
        except:
            print(f"  [WARN] Could not activate, continuing...")
        break

time.sleep(1)

# Maximize
dc.hotkey('win', 'up')
time.sleep(1)

# Screenshot before
print("\n[Step 2] Screenshot before...")
screenshot = dc.screenshot()
screenshot.save("C:/Users/QW192/.openclaw/workspace/play_before.png")

# Click play button at calculated position
print("\n[Step 3] Clicking play button...")
width, height = dc.get_screen_size()
# Play button is typically at bottom center
play_x = width // 2
play_y = height - 120

print(f"  Clicking at ({play_x}, {play_y})")
dc.click(play_x, play_y)
print("  [CLICKED!]")

# Screenshot after
print("\n[Step 4] Screenshot after...")
time.sleep(2)
screenshot2 = dc.screenshot()
screenshot2.save("C:/Users/QW192/.openclaw/workspace/play_after.png")

print("\n" + "="*60)
print("PLAY BUTTON CLICKED!")
print("Check if music is playing...")
print("="*60)
