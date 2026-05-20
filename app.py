from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

@app.route("/")
def dashboard():
    ports = [22, 80, 443, 3306]
    counts = [50, 30, 25, 15]
    log_entries = [
        ("192.168.1.5", 22),
        ("10.0.0.2", 80),
        ("203.0.113.7", 443),
    ]
    ips = [ip for ip, _ in log_entries]

    alerts = ["🚨 Dashboard initialized"]

    return render_template(
        "index.html",
        ports=ports,
        counts=counts,
        log_entries=log_entries,
        ips=ips,
        top_port=22,
        total_attacks=sum(counts),
        unique_ips=len(set(ips)),
        alerts=alerts
    )

@app.route("/alerts")
def get_alerts():
    sample_ips = ["203.0.113.7", "192.168.1.5", "10.0.0.2"]
    sample_ports = [22, 80, 443, 3306, 8080, 21]

    alerts = []
    recommendations = []

    choice = random.choice(["volume", "ip", "region", "portscan", "ml"])
    ip = random.choice(sample_ips)

    regions = [
        {"lat": 40.7128, "lon": -74.0060, "place": "New York, USA"},
        {"lat": 51.5074, "lon": -0.1278, "place": "London, UK"},
        {"lat": 35.6895, "lon": 139.6917, "place": "Tokyo, Japan"},
        {"lat": 48.8566, "lon": 2.3522, "place": "Paris, France"},
        {"lat": -33.8688, "lon": 151.2093, "place": "Sydney, Australia"}
    ]
    attack_location = random.choice(regions)
    attack_location["ip"] = ip

    if choice == "volume":
        alerts.append("🚨 Too many attacks at once!")
        recommendations.append("Scale up monitoring to handle heavy traffic.")
        attack_location["type"] = "High Volume Attack"

    elif choice == "ip":
        alerts.append(f"⚠️ Same IP keeps knocking: {ip}")
        recommendations.append("Block repeated suspicious IPs at firewall.")
        attack_location["type"] = "Suspicious IP Attack"

    elif choice == "region":
        alerts.append(f"🌍 Attack from outside region: {ip}")
        recommendations.append("Enable geo‑blocking or stricter access controls.")
        attack_location["type"] = "Foreign Region Attack"

    elif choice == "portscan":
        port = random.choice(sample_ports)
        alerts.append(f"🔒 Someone is knocking on the SSH door (port {port})")
        recommendations.append("Close unused doors and watch for repeated knocks.")
        attack_location["type"] = f"Port Scan on {port}"

    elif choice == "ml":
        alerts.append("🤖 ML flagged suspicious activity!")
        recommendations.append("Investigate flagged activity with SOC team.")
        attack_location["type"] = "ML Flagged Attack"

    return jsonify({
        "alerts": alerts,
        "recommendations": recommendations,
        "attack_location": attack_location
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)







