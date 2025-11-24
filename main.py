import subprocess

tests = [
    "tests/test_menu_navigation.py",
    "tests/test_button_clicks.py",
    "tests/test_ui_detection.py",
    "tests/test_fps_monitor.py",
    "tests/test_latency_monitor.py"
]

for t in tests:
    print(f"\nRunning: {t}")
    subprocess.call(["python", t])
