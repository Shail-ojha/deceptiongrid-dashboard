import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from utils.logger import log_event
import joblib
from collections import Counter

class MLDetector:
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100)

    def train(self, data, labels):
        self.model.fit(data, labels)
        log_event("[ML] Model trained successfully")

    def predict(self, sample):
        result = self.model.predict([sample])[0]
        proba = self.model.predict_proba([sample])[0]
        log_event(f"[ML] Prediction: {result} (confidence: {max(proba):.2f})")
        return result

    def predict_batch(self, samples):
        results = self.model.predict(samples)
        log_event(f"[ML] Batch predictions: {results}")
        return results

    def save_model(self, path="ml_model.pkl"):
        joblib.dump(self.model, path)
        log_event("[ML] Model saved")

    def load_model(self, path="ml_model.pkl"):
        self.model = joblib.load(path)
        log_event("[ML] Model loaded")

# -----------------------------
# Advanced Alert Functions
# -----------------------------

def severity_alert(port):
    if port in [22, 3306]:
        return "Critical"
    elif port == 443:
        return "High"
    else:
        return "Medium"

def check_volume(attacks_last_5min):
    if attacks_last_5min > 100:
        log_event("[ALERT] High attack volume detected!")

def check_repeated_ips(log_entries):
    ip_counts = Counter([ip for ip, _ in log_entries])
    for ip, count in ip_counts.items():
        if count > 10:
            log_event(f"[ALERT] Suspicious repeated IP: {ip} ({count} attempts)")

def geo_alert(ip, country):
    if country not in ["India"]:  # Example whitelist
        log_event(f"[ALERT] Attack from foreign region: {ip} ({country})")

def ml_alert(detector, sample):
    result = detector.predict(sample)
    if result == 1:  # 1 = malicious
        log_event("[ALERT] ML flagged malicious activity!")

# -----------------------------
# Test Block
# -----------------------------
if __name__ == "__main__":
    data = np.array([[0.1, 0.2], [0.2, 0.3], [0.3, 0.4]])
    labels = np.array([0, 1, 0])

    detector = MLDetector()
    detector.train(data, labels)

    sample = np.array([0.25, 0.35])
    ml_alert(detector, sample)

    # Simulate alerts
    check_volume(120)
    check_repeated_ips([("192.168.1.5", 22)] * 15)
    geo_alert("203.0.113.7", "USA")

