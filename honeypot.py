import socket
import threading
from utils.logger import log_event

def start_honeypot(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("0.0.0.0", port))
    s.listen(5)
    print(f"[HONEYPOT] Listening on port {port}")

    while True:
        conn, addr = s.accept()
        log_event(f"Connection attempt on port {port} from {addr}")
        conn.send(b"Fake service response\n")
        conn.close()

def deploy_honeypots(ports):
    for port in ports:
        t = threading.Thread(target=start_honeypot, args=(port,))
        t.daemon = True
        t.start()
