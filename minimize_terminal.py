import sys
sys.path.insert(0, 'C:/Users/QW192/.openclaw/skills')

import importlib.util

spec = importlib.util.spec_from_file_location("desktop_control", "C:/Users/QW192/.openclaw/skills/desktop-control/__init__.py")
dc_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dc_module)
DesktopController = dc_module.DesktopController

print("="*50)
print("MINIMIZE TERMINAL WINDOW")
print("="*50)

dc = DesktopController(failsafe=True)

# Find and minimize terminal/PowerShell window
print("\n[Step 1] Finding terminal window...")
windows = dc.get_all_windows()

terminal_found = False
for w in windows:
    # Look for terminal, PowerShell, or command prompt
    if any(keyword in w.lower() for keyword in ['powershell', 'cmd', 'terminal', '命令提示符']):
        print(f"  [FOUND] {w}")
        try:
            dc.activate_window(w)
            print("  [ACTIVATED]")
            # Minimize window using Win+Down twice
            dc.hotkey('win', 'down')
            print("  [MINIMIZED]")
            terminal_found = True
            break
        except Exception as e:
            print(f"  [ERROR] {e}")

if not terminal_found:
    print("  [NOT FOUND] No terminal window found")
    print("  [TIP] You may need to manually minimize the terminal")

print("\n" + "="*50)
print("DONE! Terminal should be minimized now.")
print("="*50)
