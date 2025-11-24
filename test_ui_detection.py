from utils.ui_detector import UIDetector

detector = UIDetector()

def test_ui_detection():
    ui = detector.locate("screenshots/play_button.png")
    assert ui is not None, "UI element not detected!"
    print("UI detection test passed")

if __name__ == "__main__":
    test_ui_detection()
