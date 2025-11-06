def get_ram_usage():
    info = {}
    with open('/proc/meminfo') as f:
        for line in f:
            key, value, *_ = line.split()
            info[key] = int(value)

    mem_total = info['MemTotal']
    mem_free = info['MemAvailable']
    used = mem_total - mem_free

    return {
        "total_mb": round(mem_total / 1024, 2),
        "used_mb": round(used / 1024, 2),
        "percent": round(used / mem_total * 100, 2)
    }
