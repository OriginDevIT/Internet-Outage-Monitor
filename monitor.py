import socket
import time
from datetime import datetime

# Configuration
CHECK_INTERVAL = 300  # 5 minutes in seconds
LOG_FILE = "internet_outages.txt"
REMOTE_SERVER = "8.8.8.8"

def is_connected():
    """Checks if the internet is reachable."""
    try:
        # Connect to Google's DNS on port 53
        socket.setdefaulttimeout(3)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((REMOTE_SERVER, 53))
        return True
    except socket.error:
        return False

def log_event(message):
    """Writes the event to the log file with a timestamp."""
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {message}\n")

def monitor():
    is_down = False
    down_start_time = None

    print(f"Monitoring started. Checking every {CHECK_INTERVAL/60} minutes...")
    
    while True:
        if is_connected():
            print(f"[{datetime.now()}] Online")
            if is_down:
                # We were down, but now we're back up!
                up_time = datetime.now()
                duration = up_time - down_start_time
                log_event(f"INTERNET RESTORED. Total downtime: {duration}")
                print(f"Internet restored. Downtime: {duration}")
                is_down = False
        else:
            if not is_down:
                # We just lost connection
                down_start_time = datetime.now()
                log_event("INTERNET DOWN")
                print("Internet connection lost...")
                is_down = True
        
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    monitor()
