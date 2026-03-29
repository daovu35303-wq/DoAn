import psutil
import time

def monitor_process():
    seen = set()

    while True:
        for proc in psutil.process_iter(['pid', 'name']):
            pid = proc.info['pid']

            if pid not in seen:
                seen.add(pid)
                print("New process:", proc.info)

        time.sleep(3)