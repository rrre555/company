import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
import time

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*60)
print("FINAL ATTEMPT: Image Recognition + Click")
print("="*60)

dc = DesktopController(failsafe=True)

# Wait for app to load
time.sleep(2)

# Step 1: Find and activate QiShui by listing all windows
print("\n[Step 1] Finding QiShui window...")
windows = dc.get_all_windows()
target_window = None
for w in windows:
    if any(keyword in w for keyword in ['汽水', 'soda', '音乐', 'QiShui']):
        target_window = w
        print(f"  [FOUND] Window: {w}")
        break

if target_window:
    dc.activate_window(target_window)
    print(f"  [ACTIVATED] {target_window}")
else:
    print("  [WARNING] Window not found by title, trying generic...")

time.sleep(1)
dc.hotkey('win', 'up')
time.sleep(1)

# Step 2: Screenshot
print("\n[Step 2] Screenshot for analysis...")
screenshot = dc.screenshot()
screenshot.save("C:/Users/QW192/.openclaw/workspace/final_screenshot.png")
print("  [OK] Saved")

# Step 3: Try both images
print("\n[Step 3] Trying image recognition...")
images_to_try = [
    ("C:/Users/QW192/.openclaw/media/inbound/795ed851-2d17-4dc9-b915-844eef3d90e7.webp", "Image 1"),
    ("C:/Users/QW192/.openclaw/media/inbound/ec240a54-a0d3-467a-9086-bc0b7dc2c794.webp", "Image 2 (New)")
]

found = False
for img_path, img_name in images_to_try:
    print(f"\n  Trying {img_name}...")
    for conf in [0.8, 0.7, 0.6, 0.5, 0.4]:
        try:
            location = dc.find_on_screen(img_path, confidence=conf)
            if location:
                x, y, w, h = location
                center_x, center_y = x + w//2, y + h//2
                print(f"    [FOUND] {img_name} at ({center_x}, {center_y}) [conf={conf}]")
                dc.click(center_x, center_y)
                print(f"    [CLICKED]!")
                found = True
                break
        except:
            pass
    if found:
        break

if not found:
    print("\n  [FALLBACK] Images not matched, using smart coordinates...")
    # Smart detection: look for circular play buttons in bottom area
    width, height = dc.get_screen_size()
    # Try common play button locations
    candidates = [
        (width//2, height - 100),
        (width//2, height - 150),
        (width//2 - 200, height - 100),
        (width//2 + 200, height - 100),
    ]
    for i, (cx, cy) in enumerate(candidates):
        print(f"    Trying location {i+1}: ({cx}, {cy})")
        dc.click(cx, cy)
        time.sleep(0.5)

# Step 4: Final screenshot
print("\n[Step 4] Final screenshot...")
time.sleep(2)
screenshot2 = dc.screenshot()
screenshot2.save("C:/Users/QW192/.openclaw/workspace/final_after_click.png")
print("  [OK] Saved")

print("\n" + "="*60)
print(f"RESULT: {'SUCCESS - Image found!' if found else 'Used coordinate fallback'}")
print("="*60)
