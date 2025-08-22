import psutil
import time

def monitor_system(interval):


    while True:

        cpu_usage = psutil.cpu_percent()
        memory_info = psutil.virtual_memory()
        print(f"CPU Usage: {cpu_usage}%, Memory Usage: {memory_info.percent}%")
        time.sleep(interval)

monitor_system(60)  # Log every 60 seconds
  
