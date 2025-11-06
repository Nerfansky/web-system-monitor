import time

def get_cpu_usage():
    def read_cpu():
        with open('/proc/stat') as f:
            line = f.readline()
            parts = line.split()[1:]
            parts = list(map(int, parts))
            idle = parts[3]
            total = sum(parts)
            return idle, total

    idle1, total1 = read_cpu()
    time.sleep(0.1)
    idle2, total2 = read_cpu()

    idle_delta = idle2 - idle1
    total_delta = total2 - total1

    usage = 100 * (1 - idle_delta / total_delta)
    return round(usage, 2)
