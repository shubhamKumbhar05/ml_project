import pandas as pd
import numpy as np
import joblib
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier

# Load labeled dataset
df = pd.read_pickle("labeled_dataset.pkl")

# Convert workload into flat features
def flatten_workload(workload):
    flat = []
    for p in workload:
        flat.extend([p["arrival_time"], p["burst_time"], p["priority"]])
    return flat

X = df["workload"].apply(flatten_workload)
X = pd.DataFrame(X.tolist())  # Expand into columns
y = df["label"]

# Build model pipeline
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("clf", RandomForestClassifier())
])

# Train model
pipeline.fit(X, y)

# Save trained model
joblib.dump(pipeline, "model.pkl")
print("✅ Model trained and saved as model.pkl")
