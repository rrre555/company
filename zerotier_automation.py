import pyautogui
import time
import os

# 设置
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

# 等待 ZeroTier 窗口出现
time.sleep(3)

# 截图查看当前状态
screenshot = pyautogui.screenshot()
screenshot.save('D:/OpenClaw/data/snapshots/zerotier_initial.png')
print("初始状态已截图")

# 尝试找到 ZeroTier 系统托盘图标并点击
# 先尝试通过 Alt+Tab 切换到 ZeroTier 窗口
try:
    # 尝试激活 ZeroTier 窗口
    import pygetwindow as gw
    windows = gw.getAllTitles()
    for title in windows:
        if 'ZeroTier' in title or 'zerotier' in title.lower():
            print(f"找到窗口: {title}")
            win = gw.getWindowsWithTitle(title)[0]
            win.activate()
            time.sleep(1)
            break
except Exception as e:
    print(f"窗口操作失败: {e}")

# 截图
time.sleep(1)
screenshot = pyautogui.screenshot()
screenshot.save('D:/OpenClaw/data/snapshots/zerotier_window.png')
print("窗口状态已截图")

# 尝试点击系统托盘区域（右下角）
screen_width, screen_height = pyautogui.size()
print(f"屏幕分辨率: {screen_width}x{screen_height}")

# 点击系统托盘区域（显示隐藏的图标）
pyautogui.click(screen_width - 50, screen_height - 20)
time.sleep(1)

screenshot = pyautogui.screenshot()
screenshot.save('D:/OpenClaw/data/snapshots/zerotier_tray.png')
print("系统托盘已截图")

print("操作完成")
