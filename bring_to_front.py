import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
import time

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*60)
print("BRING QISHUI TO FRONT AND PLAY")
print("="*60)

dc = DesktopController(failsafe=True)

# Step 1: List all windows and find QiShui
print("\n[1] Listing all windows...")
windows = dc.get_all_windows()
qishui_windows = [w for w in windows if any(k in w for k in ['汽水', 'soda', 'Soda', 'Music', '音乐'])]

print(f"  Found {len(qishui_windows)} QiShui window(s):")
for w in qishui_windows:
    print(f"    - {w}")

# Step 2: Try to activate by different methods
print("\n[2] Bringing to front...")
if qishui_windows:
    # Try the first one
    try:
        dc.activate_window(qishui_windows[0])
        print(f"  [OK] Activated: {qishui_windows[0]}")
    except Exception as e:
        print(f"  [Error] {e}")

time.sleep(2)

# Step 3: Maximize and focus
dc.hotkey('win', 'up')
time.sleep(1)
dc.hotkey('alt', 'tab')  # Ensure it's in focus
time.sleep(0.5)

# Step 4: Screenshot
print("\n[3] Screenshot...")
screenshot = dc.screenshot()
screenshot.save("C:/Users/QW192/.openclaw/workspace/qishui_front.png")

# Step 5: Get mouse position for reference
x, y = dc.get_mouse_position()
print(f"\n[4] Current mouse: ({x}, {y})")

# Step 6: Try clicking at specific music control positions
print("\n[5] Clicking potential play buttons...")
w, h = dc.get_screen_size()

# Music player controls are typically:
# - Bottom area of the player window
# - Play button is usually a circle or triangle icon
# - May have prev/next buttons beside it

# Try more positions
control_positions = [
    (w//2, h-80, "very bottom center"),
    (w//2, h-120, "bottom center"),
    (w//2, h-160, "mid bottom"),
    (w//2-80, h-100, "left control"),
    (w//2+80, h-100, "right control"),
    (w//2, h-200, "higher up"),
]

for cx, cy, desc in control_positions:
    print(f"  {desc}: ({cx}, {cy})")
    dc.click(cx, cy)
    time.sleep(1.5)

print("\n" + "="*60)
print("Tried all positions. Check if playing now.")
print("="*60)
