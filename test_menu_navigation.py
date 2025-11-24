from utils.ui_detector import UIDetector
from utils.actions import Actions

detector = UIDetector()

def test_menu_navigation():
    play_btn = detector.locate("screenshots/play_button.png")
    assert play_btn is not None, "Play button not found!"
    Actions.click(play_btn[0], play_btn[1])
    Actions.wait(2)
    print("Menu navigation test passed")

if __name__ == "__main__":
    test_menu_navigation()
