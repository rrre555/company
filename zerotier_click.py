import pyautogui
import time

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.3

# 点击搜索结果中的 ZeroTier 应用（打开）
# 根据截图，"打开" 按钮在右侧
screen_width, screen_height = pyautogui.size()
print(f"屏幕分辨率: {screen_width}x{screen_height}")

# 点击"打开"按钮的位置（根据截图估算）
# 搜索窗口在中间偏右，打开按钮在右侧信息面板中
open_button_x = screen_width // 2 + 200
open_button_y = screen_height // 2 + 50

print(f"点击位置: ({open_button_x}, {open_button_y})")
pyautogui.click(open_button_x, open_button_y)
time.sleep(3)

# 截图查看打开的 ZeroTier 窗口
screenshot = pyautogui.screenshot()
screenshot.save('D:/OpenClaw/data/snapshots/zerotier_opened.png')
print("ZeroTier 已打开并截图")

print("完成")
