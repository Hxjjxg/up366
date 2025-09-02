import pyautogui
import time

# 给你 3 秒时间切换到目标软件窗口
time.sleep(3)

# 模拟输入文本
pyautogui.write("", interval=0.05)  # 每个字符间隔0.05秒

# 模拟按回车键
pyautogui.press("enter")
