from utils.latency_checker import LatencyChecker

def test_latency():
    latency = LatencyChecker.ping()
    print(f"Latency: {latency} ms")

if __name__ == "__main__":
    test_latency()
