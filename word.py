import xml.etree.ElementTree as ET
import pyautogui
import time

# 读取 XML 文件（注意路径使用原始字符串）
tree = ET.parse(r'C:\Users\lenov\Downloads\2\1.xml')
root = tree.getroot()

# 提取所有答案
answers = []
for element in root.findall('element'):
    for answer in element.findall('answers/answer'):
        if answer is not None and answer.text:
            text = answer.text.strip()
            # 如果有斜杠，只取第一个单词
            if '/' in text:
                text = text.split('/')[0].strip()
            answers.append(text)
# 给你几秒切换到目标窗口
print("请切换到目标窗口，3秒后开始自动输入...")
time.sleep(3)

# 自动输入答案，每个输入后按 Tab
for ans in answers:
    pyautogui.write(ans, interval=0.05)
    pyautogui.press('tab')
    time.sleep(0.2)
