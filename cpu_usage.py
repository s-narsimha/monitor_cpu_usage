import psutil
import time

CPU_THRESHOLD = 20 #Since my CPU is not reaching more than 20% I've set thershold to 20 to verify if the code is running or not

def monitor_cpu_usage():
    try:
        print("Monitoring CPU usage...\n")
        
        while True:
            cpu_usage = psutil.cpu_percent(interval=1)
            
            print(f"Current CPU usage: {cpu_usage}%")
            
            if cpu_usage > CPU_THRESHOLD:
                print(f"Alert! CPU usage exceeds threshold: {cpu_usage}%")
            
            time.sleep(1)
    
    except KeyboardInterrupt:
        print("\nMonitoring stopped by the user.")
    
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    monitor_cpu_usage()