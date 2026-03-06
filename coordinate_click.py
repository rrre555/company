import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
import time

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*60)
print("COORDINATE-BASED PLAY BUTTON CLICK")
print("="*60)

dc = DesktopController(failsafe=True)

# Get screen size
width, height = dc.get_screen_size()
print(f"\n[Screen] {width}x{height}")

# QiShui music player control positions for 2560x1440
# Based on typical music player layout:
# - Play button: center bottom area
# - Previous: left of play
# - Next: right of play
# - Progress bar: above controls

# Calculate positions
CENTER_X = width // 2
BOTTOM_Y = height - 100

# Play button is typically at bottom center
PLAY_X = CENTER_X
PLAY_Y = BOTTOM_Y - 20

# Alternative positions to try
positions = [
    (CENTER_X, BOTTOM_Y - 20, "Center play button"),
    (CENTER_X - 50, BOTTOM_Y - 20, "Left of center"),
    (CENTER_X + 50, BOTTOM_Y - 20, "Right of center"),
    (CENTER_X, BOTTOM_Y - 50, "Higher up"),
    (CENTER_X, height - 150, "Higher position"),
]

print("\n[Step 1] Activating QiShui window...")
dc.activate_window("汽水")
time.sleep(0.5)
dc.hotkey('win', 'up')  # Maximize
time.sleep(1)

print("\n[Step 2] Taking before screenshot...")
screenshot = dc.screenshot()
screenshot.save("C:/Users/QW192/.openclaw/workspace/coord_before.png")

print("\n[Step 3] Trying multiple coordinate positions...")
for i, (x, y, desc) in enumerate(positions, 1):
    print(f"\n  [{i}] {desc}: ({x}, {y})")
    dc.click(x, y)
    time.sleep(0.8)

print("\n[Step 4] Taking after screenshot...")
time.sleep(1)
screenshot2 = dc.screenshot()
screenshot2.save("C:/Users/QW192/.openclaw/workspace/coord_after.png")

print("\n" + "="*60)
print("COORDINATE CLICKS COMPLETED!")
print(f"Tried {len(positions)} positions")
print("="*60)
