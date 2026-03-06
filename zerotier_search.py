import pyautogui
import time
import subprocess
import os

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.2

# 方法1: 尝试使用 ZeroTier 的 API 直接添加
# 先检查 ZeroTier 服务是否运行
print("检查 ZeroTier 服务状态...")

# 启动 ZeroTier 桌面客户端
zerotier_path = r"C:\Program Files (x86)\ZeroTier\One\zerotier_desktop_ui.exe"
if os.path.exists(zerotier_path):
    print(f"启动 ZeroTier 客户端: {zerotier_path}")
    subprocess.Popen([zerotier_path])
    time.sleep(3)
else:
    print("未找到 ZeroTier 桌面客户端")

# 截图查看桌面
screenshot = pyautogui.screenshot()
screenshot.save('D:/OpenClaw/data/snapshots/desktop_before.png')

# 尝试通过 Win+S 搜索 ZeroTier
pyautogui.hotkey('win', 's')
time.sleep(0.5)
pyautogui.typewrite('ZeroTier', interval=0.01)
time.sleep(1)

# 截图搜索结果
screenshot = pyautogui.screenshot()
screenshot.save('D:/OpenClaw/data/snapshots/zerotier_search.png')
print("搜索 ZeroTier 已截图")

# 按 Enter 打开
pyautogui.press('enter')
time.sleep(2)

# 截图打开的窗口
screenshot = pyautogui.screenshot()
screenshot.save('D:/OpenClaw/data/snapshots/zerotier_app.png')
print("ZeroTier 应用已截图")

print("操作完成 - 请查看截图")
