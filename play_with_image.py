import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
import time

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*50)
print("PLAY MUSIC WITH IMAGE RECOGNITION")
print("="*50)

dc = DesktopController(failsafe=True)

# Step 1: Activate QiShui window
print("\n[Step 1] Activating QiShui window...")
dc.activate_window("汽水")
time.sleep(1)
dc.hotkey('win', 'up')
time.sleep(1)

# Step 2: Take screenshot to see current state
print("\n[Step 2] Taking screenshot...")
screenshot = dc.screenshot()
screenshot.save("C:/Users/QW192/.openclaw/workspace/qishui_current.png")
print("[OK] Screenshot saved")

# Step 3: Try to find play button using the image
print("\n[Step 3] Trying to find play button...")
button_image = "C:/Users/QW192/.openclaw/media/inbound/795ed851-2d17-4dc9-b915-844eef3d90e7.webp"

try:
    location = dc.find_on_screen(button_image, confidence=0.6)
    if location:
        x, y, w, h = location
        center_x = x + w // 2
        center_y = y + h // 2
        print(f"[FOUND] Button at ({center_x}, {center_y})")
        dc.click(center_x, center_y)
        print("[OK] Clicked!")
    else:
        print("[NOT FOUND] Trying alternative method...")
        # Alternative: Click where play button usually is (bottom center)
        width, height = dc.get_screen_size()
        play_x = width // 2
        play_y = height - 150
        print(f"[ALT] Clicking typical play button location: ({play_x}, {play_y})")
        dc.click(play_x, play_y)
        print("[OK] Clicked!")
except Exception as e:
    print(f"[ERROR] {e}")
    # Fallback: click center bottom
    width, height = dc.get_screen_size()
    dc.click(width // 2, height - 150)

# Step 4: Wait and screenshot
print("\n[Step 4] Waiting and taking final screenshot...")
time.sleep(2)
screenshot2 = dc.screenshot()
screenshot2.save("C:/Users/QW192/.openclaw/workspace/qishui_after_play.png")
print("[OK] Done!")

print("\n" + "="*50)
print("PLAY BUTTON CLICKED!")
print("="*50)
