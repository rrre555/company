import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
import time

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*60)
print("IMAGE RECOGNITION - ATTEMPT 2 (NEW IMAGE)")
print("="*60)

dc = DesktopController(failsafe=True)

# Step 1: Check all windows
print("\n[Step 1] Checking all windows...")
windows = dc.get_all_windows()
for w in windows[:10]:
    if '汽水' in w or 'soda' in w.lower() or '音乐' in w:
        print(f"  [FOUND] {w}")

dc.activate_window("汽水")
dc.hotkey('win', 'up')
time.sleep(1)

# Step 2: Screenshot first
print("\n[Step 2] Taking screenshot...")
screenshot = dc.screenshot()
screenshot.save("C:/Users/QW192/.openclaw/workspace/before_find_v2.png")

# Step 3: Try new image with different confidence levels
print("\n[Step 3] Trying new image with different confidence levels...")
button_image_v2 = "C:/Users/QW192/.openclaw/media/inbound/ec240a54-a0d3-467a-9086-bc0b7dc2c794.webp"

found = False
for conf in [0.9, 0.8, 0.7, 0.6, 0.5]:
    print(f"  Trying confidence={conf}...")
    try:
        location = dc.find_on_screen(button_image_v2, confidence=conf)
        if location:
            x, y, w, h = location
            center_x = x + w // 2
            center_y = y + h // 2
            print(f"  [FOUND] at ({center_x}, {center_y}) with conf={conf}")
            dc.click(center_x, center_y)
            print(f"  [CLICKED]!")
            found = True
            break
    except Exception as e:
        print(f"  [ERROR] {e}")

if not found:
    print("\n[ALT] Image not found, using coordinate-based click...")
    width, height = dc.get_screen_size()
    # Play button is usually bottom center
    dc.click(width // 2, height - 120)
    print(f"  [CLICKED] at ({width // 2}, {height - 120})")

# Step 4: Screenshot after
print("\n[Step 4] Taking final screenshot...")
time.sleep(1)
screenshot2 = dc.screenshot()
screenshot2.save("C:/Users/QW192/.openclaw/workspace/after_find_v2.png")

print("\n" + "="*60)
if found:
    print("SUCCESS: Play button found and clicked!")
else:
    print("USED FALLBACK: Clicked typical play button location")
print("="*60)
