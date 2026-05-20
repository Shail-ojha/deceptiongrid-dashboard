from flask import Flask, render_template
import os
from collections import Counter

app = Flask(__name__)
LOG_FILE = "data/attacks.log"

def parse_logs():
    entries = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            for line in f:
                if "Connection attempt" in line:
                    parts = line.split(" ")
                    try:
                        port = int(parts[7])   # extract port
                        ip = parts[10].strip("('").split(",")[0]  # extract IP
                        entries.append((ip, port))
                    except:
                        pass
    return entries

@app.route("/")
def index():
    entries = parse_logs()  # [(ip, port), ...]
    ports = [p for _, p in entries]
    ips = [i for i, _ in entries]
    counts = Counter(ports)

    total_attacks = len(ports)
    unique_ips = len(set(ips))
    top_port = counts.most_common(1)[0][0] if counts else None

    return render_template("index.html",
                           ports=list(counts.keys()),
                           counts=list(counts.values()),
                           total_attacks=total_attacks,
                           unique_ips=unique_ips,
                           top_port=top_port,
                           log_entries=entries)

