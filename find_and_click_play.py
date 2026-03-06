import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
import time

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*50)
print("FIND PLAY BUTTON & CLICK")
print("="*50)

dc = DesktopController(failsafe=True)

# Step 1: Try to find the play button image on screen
print("\n[Step 1] Searching for play button on screen...")
button_image = "C:/Users/QW192/.openclaw/media/inbound/795ed851-2d17-4dc9-b915-844eef3d90e7.webp"

location = dc.find_on_screen(button_image, confidence=0.7)

if location:
    x, y, w, h = location
    center_x = x + w // 2
    center_y = y + h // 2
    print(f"[FOUND] Play button at: ({center_x}, {center_y})")
    
    # Step 2: Click the play button
    print("\n[Step 2] Clicking play button...")
    dc.click(center_x, center_y)
    print(f"[OK] Clicked at ({center_x}, {center_y})")
    
    result = "SUCCESS"
else:
    print("[NOT FOUND] Play button not found on screen")
    print("[INFO] Make sure QiShui music is visible")
    result = "NOT FOUND"

# Step 3: Screenshot for verification
print("\n[Step 3] Taking screenshot...")
time.sleep(1)
screenshot = dc.screenshot()
screenshot.save("C:/Users/QW192/.openclaw/workspace/after_play_click.png")
print("[OK] Screenshot saved")

print("\n" + "="*50)
print(f"RESULT: {result}")
print("="*50)
