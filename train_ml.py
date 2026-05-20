from ml_detector import MLDetector
import numpy as np

# Synthetic dataset: 0 = benign, 1 = malicious
X = np.array([
    [10, 200, 1],   # benign traffic
    [15, 180, 0],   # benign traffic
    [500, 50, 1],   # malicious traffic
    [600, 40, 1],   # malicious traffic
])
y = np.array([0, 0, 1, 1])

detector = MLDetector()
detector.train(X, y)

# Test predictions
sample1 = [12, 190, 1]   # looks benign
sample2 = [550, 45, 1]   # looks malicious

print("Prediction for sample1:", detector.predict(sample1))
print("Prediction for sample2:", detector.predict(sample2))