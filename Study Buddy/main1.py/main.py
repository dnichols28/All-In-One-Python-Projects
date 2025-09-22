# Section 1: Setup, synthetic training data, and model training

import time
import math
import random
import threading
from datetime import datetime
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import joblib  # to save/load model

# Config
MODEL_PATH = "traffic_model.joblib"
RANDOM_STATE = 42
SEGMENTS = [
    {"id": 0, "lat": 40.7128, "lon": -74.0060},  # example segment (NYC)
    {"id": 1, "lat": 40.730610, "lon": -73.935242},
    {"id": 2, "lat": 40.758896, "lon": -73.985130},
    {"id": 3, "lat": 40.748817, "lon": -73.985428},
]
# For demonstration we predict "travel_time_seconds" on a short segment.

def haversine_meters(lat1, lon1, lat2, lon2):
    """Compute distance in meters between two lat/lon points."""
    R = 6371000
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*(math.sin(dlambda/2)**2)
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))

def generate_synthetic_history(n_samples=5000, segments=SEGMENTS, seed=RANDOM_STATE):
    """Create synthetic historical data for training the ML model."""
    random.seed(seed)
    rows = []
    for _ in range(n_samples):
        seg = random.choice(segments)
        # simulate time features
        hour = random.randint(0, 23)
        dow = random.randint(0, 6)  # day of week
        # simulate traffic baseline by hour (rush hours slower)
        baseline = 30  # baseline travel time in seconds for segment
        rush_multiplier = 1.0
        if 7 <= hour <= 9 or 16 <= hour <= 18:
            rush_multiplier = random.uniform(1.3, 2.5)
        else:
            rush_multiplier = random.uniform(0.8, 1.2)
        # simulate weather/incident noise
        incident = 1 if random.random() < 0.03 else 0
        weather_factor = random.uniform(0.9, 1.4)
        travel_time = baseline * rush_multiplier * weather_factor + incident * random.uniform(30, 120)
        # vehicle speed (m/s) roughly segment_length / travel_time (we simulate)
        seg_length_m = random.uniform(200, 800)  # meters
        avg_speed = seg_length_m / travel_time  # m/s
        rows.append({
            "segment_id": seg["id"],
            "hour": hour,
            "dow": dow,
            "incident": incident,
            "seg_length_m": seg_length_m,
            "avg_speed_mps": avg_speed,
            "travel_time_s": travel_time
        })
    return pd.DataFrame(rows)

# Train model (or load if exists)
def train_or_load_model():
    try:
        model = joblib.load(MODEL_PATH)
        print("Loaded existing model from", MODEL_PATH)
        return model
    except Exception:
        print("Training new model on synthetic data...")
        df = generate_synthetic_history()
        X = df[["segment_id", "hour", "dow", "incident", "seg_length_m", "avg_speed_mps"]]
        y = df["travel_time_s"]
        X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.15, random_state=RANDOM_STATE)
        model = RandomForestRegressor(n_estimators=100, random_state=RANDOM_STATE)
        model.fit(X_train, y_train)
        preds = model.predict(X_val)
        mae = mean_absolute_error(y_val, preds)
        print(f"Model trained. Validation MAE: {mae:.2f} seconds")
        joblib.dump(model, MODEL_PATH)
        print("Saved model to", MODEL_PATH)
        return model

model = train_or_load_model()
