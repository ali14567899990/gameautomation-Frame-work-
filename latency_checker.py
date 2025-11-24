import subprocess
import platform

class LatencyChecker:

    @staticmethod
    def ping(server="8.8.8.8"):
        try:
            system = platform.system().lower()
            if system == 'windows':
                output = subprocess.check_output(
                    ["ping", "-n", "1", server], universal_newlines=True
                )
                for line in output.splitlines():
                    if "Average" in line:
                        latency = line.split(" = ")[-1].replace("ms", "")
                        return float(latency)
            else:
                output = subprocess.check_output(
                    ["ping", "-c", "1", server], universal_newlines=True
                )
                for line in output.splitlines():
                    if "time=" in line:
                        latency = line.split("time=")[-1].split(" ")[0].replace("ms","")
                        return float(latency)
        except Exception:
            return None
