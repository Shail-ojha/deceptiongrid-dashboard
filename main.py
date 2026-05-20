from honeypot import deploy_honeypots
from mtd import reconfigure_services
import threading
from config import HONEYPOT_PORTS

if __name__ == "__main__":
    # Start honeypots
    threading.Thread(target=deploy_honeypots, args=(HONEYPOT_PORTS,), daemon=True).start()

    # Start moving target defense
    threading.Thread(target=reconfigure_services, daemon=True).start()

    print("[SYSTEM] DeceptionGrid AI running... Press Ctrl+C to stop.")
    while True:
        pass