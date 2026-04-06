import psutil
import time
from src.convert import binary_to_image
from src.predict import predict_image

TEMP_IMG = "temp.png"

def monitor():
    seen = set()

    while True:
        for proc in psutil.process_iter(['pid', 'name', 'exe']):
            pid = proc.info['pid']

            if pid not in seen:
                seen.add(pid)

                exe = proc.info['exe']

                if exe:
                    try:
                        binary_to_image(exe, TEMP_IMG)
                        result = predict_image(TEMP_IMG)

                        print(f"[{proc.info['name']}] -> {result}")

                    except:
                        pass

        time.sleep(5)