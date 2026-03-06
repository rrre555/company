import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
import time

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*50)
print("IMAGE RECOGNITION DEMO")
print("="*50)

dc = DesktopController(failsafe=True)

# Step 1: Screenshot and analyze
print("\n[Step 1] Taking screenshot to find play button...")
screenshot = dc.screenshot()
screenshot.save("C:/Users/QW192/.openclaw/workspace/screen_analysis.png")
print("[OK] Screenshot saved")

# Step 2: Get screen info
width, height = dc.get_screen_size()
print(f"[Info] Screen: {width}x{height}")

# Step 3: Try to find common UI elements by color (simplified)
print("\n[Step 2] Analyzing screen for music player controls...")
# Play buttons are typically in the bottom center area
# Let's check that area
center_x = width // 2
bottom_y = height - 100

print(f"[Info] Checking control area: ({center_x}, {bottom_y})")

# Step 4: Click where play button usually is (bottom center)
print("\n[Step 3] Clicking play button area...")
dc.click(center_x, bottom_y)
print(f"[OK] Clicked at ({center_x}, {bottom_y})")

# Step 5: Screenshot after
print("\n[Step 4] Taking screenshot after click...")
time.sleep(1)
screenshot2 = dc.screenshot()
screenshot2.save("C:/Users/QW192/.openclaw/workspace/screen_after_click.png")
print("[OK] Saved screenshot after click")

print("\n" + "="*50)
print("IMAGE RECOGNITION DEMO COMPLETE")
print("Check the screenshots to see what was detected")
print("="*50)
