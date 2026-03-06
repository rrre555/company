import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
import time

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*60)
print("IMAGE RECOGNITION WITH PNG FORMAT")
print("="*60)

dc = DesktopController(failsafe=True)

# Step 1: Activate window
print("\n[Step 1] Activating QiShui...")
dc.activate_window("汽水")
dc.hotkey('win', 'up')
time.sleep(1)

# Step 2: Screenshot
print("\n[Step 2] Screenshot...")
screenshot = dc.screenshot()
screenshot.save("C:/Users/QW192/.openclaw/workspace/png_test_before.png")
print("  [OK] Saved")

# Step 3: Try PNG images
print("\n[Step 3] Trying PNG images...")
png_images = [
    ("C:/Users/QW192/.openclaw/media/inbound/795ed851-2d17-4dc9-b915-844eef3d90e7.png", "Play Button 1 (PNG)"),
    ("C:/Users/QW192/.openclaw/media/inbound/ec240a54-a0d3-467a-9086-bc0b7dc2c794.png", "Play Button 2 (PNG)")
]

found = False
for img_path, img_name in png_images:
    print(f"\n  Trying {img_name}...")
    for conf in [0.9, 0.8, 0.7, 0.6, 0.5, 0.4]:
        try:
            location = dc.find_on_screen(img_path, confidence=conf)
            if location:
                x, y, w, h = location
                cx, cy = x + w//2, y + h//2
                print(f"    [FOUND] {img_name} at ({cx}, {cy}) [conf={conf}]")
                dc.click(cx, cy)
                print(f"    [CLICKED] Play button!")
                found = True
                break
        except Exception as e:
            pass
    if found:
        break

if not found:
    print("\n  [NOT FOUND] PNG images also not matched")
    print("  [ANALYSIS] Possible reasons:")
    print("    - QiShui not in playing view")
    print("    - Different screen resolution when image was captured")
    print("    - Button appearance changed")
    print("  [FALLBACK] Clicking typical location...")
    w, h = dc.get_screen_size()
    dc.click(w//2, h - 120)

# Step 4: Final screenshot
print("\n[Step 4] Final screenshot...")
time.sleep(2)
screenshot2 = dc.screenshot()
screenshot2.save("C:/Users/QW192/.openclaw/workspace/png_test_after.png")
print("  [OK] Saved")

print("\n" + "="*60)
print(f"RESULT: {'SUCCESS with PNG!' if found else 'PNG also failed - used fallback'}")
print("="*60)
