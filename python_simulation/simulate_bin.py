import time
import csv
import random
from datetime import datetime
import os

LOG_FILE = "../data/waste_logs.csv"

def log_data():
    level = random.randint(0, 100)
    
    # Refactored conditional to satisfy SonarLint
    if level > 80:
        status = "Full"
    elif level > 40:
        status = "Half-Full"
    else:
        status = "Empty"
        
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Save to CSV
    file_exists = os.path.isfile(LOG_FILE)
    with open(LOG_FILE, mode='a', newline='') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Timestamp", "FillPercentage", "Status"])
        writer.writerow([timestamp, f"{level}%", status])
    
    print(f"[{timestamp}] Level: {level}% | Status: {status}")

print("Simulation started. Press Ctrl+C to stop.")
try:
    while True:
        log_data()
        time.sleep(5)
except KeyboardInterrupt:
    print("\nSimulation stopped.")