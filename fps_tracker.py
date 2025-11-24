import time

class FPSTracker:

    @staticmethod
    def measure_fps(frames=60):
        # Simple simulated FPS measurement (use platform-specific capture for real FPS)
        start = time.time()
        for _ in range(frames):
            time.sleep(0.016)  # simulate ~60 FPS
        end = time.time()
        fps = frames / (end - start)
        return fps
