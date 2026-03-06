import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("MINIMIZING TERMINAL WINDOW...")

dc = DesktopController(failsafe=True)

# Get current window title and minimize it
import ctypes
hwnd = ctypes.windll.user32.GetForegroundWindow()

# Minimize current window (SW_MINIMIZE = 6)
ctypes.windll.user32.ShowWindow(hwnd, 6)

print("Terminal minimized! Now you can see the desktop.")
