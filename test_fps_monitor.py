from utils.fps_tracker import FPSTracker

def test_fps():
    fps = FPSTracker.measure_fps()
    print(f"FPS (simulated): {fps}")

if __name__ == "__main__":
    test_fps()
