import cv2
import numpy as np
import pyautogui

class UIDetector:
    def __init__(self, threshold=0.85):
        self.threshold = threshold

    def locate(self, template_path):
        # take screenshot and convert to grayscale
        screen = pyautogui.screenshot()
        screen = np.array(screen)
        screen = cv2.cvtColor(screen, cv2.COLOR_BGR2GRAY)

        # load template in grayscale
        template = cv2.imread(template_path, 0)
        if template is None:
            print(f"Template not found: {template_path}")
            return None

        w, h = template.shape[::-1]
        result = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
        loc = np.where(result >= self.threshold)

        for pt in zip(*loc[::-1]):
            # return center point of first match
            return (pt[0] + w//2, pt[1] + h//2)

        return None
