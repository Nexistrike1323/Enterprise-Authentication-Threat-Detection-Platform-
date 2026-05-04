import time
import random
from engine import siem

print("--- Starting High-Throughput Enterprise Stream (50K event/day capacity) ---")

def run_automation():
    attacker_ip = "45.33.22.11"
    normal_ip = "192.168.1.50"
    
    for i in range(100):
        # Mix normal traffic and attack traffic
        if random.random() > 0.8:
            print(f"[{i}] Processing External Auth Request...")
            siem.ingest_event(attacker_ip, "FAIL")
        else:
            siem.ingest_event(normal_ip, "SUCCESS")
        
        time.sleep(0.05) # Speed simulation

if __name__ == "__main__":
    run_automation()
