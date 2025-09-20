import joblib
import pandas as pd

# Load trained model
model = joblib.load("model.pkl")

# Take user input
n = int(input("Enter number of processes: "))
workload = []
for i in range(n):
    print(f"Process {i+1}:")
    arrival = int(input("  Arrival Time: "))
    burst = int(input("  Burst Time: "))
    priority = int(input("  Priority (lower = higher priority): "))
    workload.extend([arrival, burst, priority])

# Pad with zeros if fewer processes than max training size
max_features = model.n_features_in_
if len(workload) < max_features:
    workload.extend([0] * (max_features - len(workload)))

# Convert to DataFrame for prediction
features = pd.DataFrame([workload])

# Predict
prediction = model.predict(features)[0]
print(f"✅ Recommended Scheduling Algorithm: {prediction}")
