import pyautogui
import time
import subprocess

# 设置
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.3

# 启动 ZeroTier 桌面客户端
subprocess.Popen([r"C:\Program Files (x86)\ZeroTier\One\zerotier_desktop_ui.exe"])
time.sleep(3)

# 获取屏幕尺寸
screen_width, screen_height = pyautogui.size()
print(f"屏幕分辨率: {screen_width}x{screen_height}")

# 尝试找到并激活 ZeroTier 窗口
import pygetwindow as gw
zerotier_window = None

# 尝试多种可能的窗口标题
possible_titles = ['ZeroTier', 'zerotier', 'Zero Tier', '零层', 'ZeroTier One']
for title in possible_titles:
    try:
        windows = gw.getWindowsWithTitle(title)
        if windows:
            zerotier_window = windows[0]
            print(f"找到窗口: {zerotier_window.title}")
            break
    except:
        continue

if zerotier_window:
    try:
        zerotier_window.activate()
        time.sleep(1)
        
        # 截图当前窗口
        screenshot = pyautogui.screenshot()
        screenshot.save('D:/OpenClaw/data/snapshots/zerotier_active.png')
        print("窗口已激活并截图")
        
        # 获取窗口位置和大小
        left, top, width, height = zerotier_window.left, zerotier_window.top, zerotier_window.width, zerotier_window.height
        print(f"窗口位置: ({left}, {top}), 大小: {width}x{height}")
        
    except Exception as e:
        print(f"激活窗口失败: {e}")
else:
    print("未找到 ZeroTier 窗口，尝试通过系统托盘操作")
    
    # 点击系统托盘区域展开隐藏图标
    pyautogui.click(screen_width - 100, screen_height - 20)
    time.sleep(1)
    
    # 截图
    screenshot = pyautogui.screenshot()
    screenshot.save('D:/OpenClaw/data/snapshots/zerotier_tray_expanded.png')
    print("系统托盘已展开并截图")

print("操作完成")
