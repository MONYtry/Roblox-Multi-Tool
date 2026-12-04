import psutil
import time

def getProcessUsage(pid):
    try:
        process = psutil.Process(pid)

        process.cpu_percent(interval=None)
        time.sleep(1)
        # Verhindert das Addieren der Kerne 
        cpu = process.cpu_percent(interval=None)
        cpu = cpu / psutil.cpu_count(logical=True)
        # Holt sich RAM Usage
        ram = process.memory_info().rss / (1024 * 1024)
        return f"CPU {cpu:.2f} % RAM {ram:.2f} MB"
    
    except psutil.NoSuchProcess or psutil.AccessDenied:
        print("Error")