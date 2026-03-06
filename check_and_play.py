import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
import time

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*60)
print("CHECK AND CONTROL QISHUI")
print("="*60)

dc = DesktopController(failsafe=True)

# Wait for app to load
time.sleep(3)

# Step 1: Find all windows
print("\n[1] Finding windows...")
windows = dc.get_all_windows()
for w in windows[:15]:
    if any(k in w for k in ['汽水', 'soda', '音乐', 'Music', 'QiShui']):
        print(f"  [FOUND] {w}")

# Step 2: Activate QiShui
print("\n[2] Activating QiShui...")
try:
    dc.activate_window("汽水")
    print("  [OK] Activated")
except:
    print("  [WARN] Could not activate by title")

time.sleep(1)

# Step 3: Maximize
dc.hotkey('win', 'up')
time.sleep(1)

# Step 4: Screenshot to see current state
print("\n[3] Screenshot...")
screenshot = dc.screenshot()
screenshot.save("C:/Users/QW192/.openclaw/workspace/qishui_state.png")
print("  [OK] Saved to qishui_state.png")

# Step 5: Get screen info
w, h = dc.get_screen_size()
print(f"\n[4] Screen: {w}x{h}")

# Step 6: Try to find and click play button at different positions
print("\n[5] Trying to play...")

# Try typical play button positions
positions = [
    (w//2, h-100, "bottom center"),
    (w//2, h-150, "higher center"),
    (w//2-100, h-100, "left of center"),
    (w//2+100, h-100, "right of center"),
]

for x, y, desc in positions:
    print(f"  Clicking {desc}: ({x}, {y})")
    dc.click(x, y)
    time.sleep(1)

print("\n" + "="*60)
print("Done! Check if music is playing.")
print("="*60)
