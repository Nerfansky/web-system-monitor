import psutil
import time

def get_uptime():
    seconds = int(time.time() - psutil.boot_time())

    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    sec = seconds % 60

    return f"{hours}h {minutes}m {sec}s"
