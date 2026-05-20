import random, time
from utils.logger import log_event
from config import MTD_INTERVAL

def reconfigure_services():
    while True:
        new_ip = f"192.168.1.{random.randint(2,254)}"
        log_event(f"[MTD] Reconfigured service to {new_ip}")
        time.sleep(MTD_INTERVAL)