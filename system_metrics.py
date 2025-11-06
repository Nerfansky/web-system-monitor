import time
import psutil

def get_cpu_usage():
    return round(psutil.cpu_percent(interval=0.1), 2)

def get_ram_usage():
    ram = psutil.virtual_memory()
    return {
        "total_mb": round(ram.total / 1024 / 1024, 2),
        "used_mb": round(ram.used / 1024 / 1024, 2),
        "percent": round(ram.percent, 2),
    }

def get_uptime():
    seconds = int(time.time() - psutil.boot_time())

    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    sec = seconds % 60

    return f"{hours}h {minutes}m {sec}s"
