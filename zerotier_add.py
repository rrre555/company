import pyautogui
import time

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.3

# 根据截图，"添加成员设备" 按钮在右上角
# 屏幕分辨率 1920x1080
# 按钮大约在右上角区域

# 先点击浏览器窗口激活它
pyautogui.click(960, 300)
time.sleep(0.5)

# 点击 "添加成员设备" 按钮（黄色按钮在右上角）
# 根据截图估算位置
add_button_x = 1650
add_button_y = 420

print(f"点击 '添加成员设备' 按钮: ({add_button_x}, {add_button_y})")
pyautogui.click(add_button_x, add_button_y)
time.sleep(2)

# 截图查看弹出的对话框
screenshot = pyautogui.screenshot()
screenshot.save('D:/OpenClaw/data/snapshots/zerotier_add_device.png')
print("添加设备对话框已截图")

print("完成")
