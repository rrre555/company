import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util
spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)

DesktopController = dc_module.DesktopController

print("Desktop Control Skill Test")
print("-" * 40)

# 初始化控制器
dc = DesktopController(failsafe=True)
print("[OK] Controller initialized")

# 获取屏幕尺寸
width, height = dc.get_screen_size()
print(f"[OK] Screen size: {width}x{height}")

# 获取鼠标当前位置
x, y = dc.get_mouse_position()
print(f"[OK] Mouse position: ({x}, {y})")

# 截图
screenshot = dc.screenshot()
screenshot.save("C:/Users/QW192/.openclaw/workspace/screenshot_test.png")
print("[OK] Screenshot saved")

print("-" * 40)
print("Desktop-control skill is working!")
