import pyautogui
import time

class Actions:

    @staticmethod
    def click(x, y):
        pyautogui.moveTo(x, y, duration=0.2)
        pyautogui.click()

    @staticmethod
    def press(key):
        pyautogui.press(key)

    @staticmethod
    def write(text):
        pyautogui.write(text, interval=0.05)

    @staticmethod
    def wait(sec):
        time.sleep(sec)
