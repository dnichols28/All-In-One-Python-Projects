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
# Section 2: GPS ingestion + map-matching + feature extraction

def find_nearest_segment(lat, lon, segments=SEGMENTS):
    """Find the nearest road segment (simple map-matching by proximity)."""
    best = None
    best_dist = float("inf")
    for seg in segments:
        d = haversine_meters(lat, lon, seg["lat"], seg["lon"])
        if d < best_dist:
            best_dist = d
            best = seg
    return best, best_dist

def extract_features_from_gps(gps_point, segments=SEGMENTS):
    """
    gps_point: dict with keys {lat, lon, speed_mps (optional), timestamp (datetime)}
    Returns a feature vector compatible with training.
    """
    seg, dist = find_nearest_segment(gps_point["lat"], gps_point["lon"], segments)
    hour = gps_point["timestamp"].hour
    dow = gps_point["timestamp"].weekday()
    # If device reports speed, use it; otherwise estimate speed from previous points (not implemented here).
    avg_speed_mps = gps_point.get("speed_mps", None)
    # If no speed, set to -1 to indicate missing (model trained with some speed variations, though)
    if avg_speed_mps is None:
        # fallback: use typical speed based on time of day heuristic
        if 7 <= hour <= 9 or 16 <= hour <= 18:
            avg_speed_mps = 6.0  # slower in rush hour (m/s ~21.6 km/h)
        else:
            avg_speed_mps = 12.0  # m/s ~43.2 km/h
    # incident placeholder: if distance from segment center > threshold maybe it's off-route; we set 0
    incident = 0
    # segment length placeholder: use prior synthetic average per segment (or fixed)
    seg_length_m = 400.0
    features = {
        "segment_id": seg["id"],
        "hour": hour,
        "dow": dow,
        "incident": incident,
        "seg_length_m": seg_length_m,
        "avg_speed_mps": avg_speed_mps,
        "distance_to_segment_m": dist
    }
    return features
# Section 3: Real-time loop that ingests GPS points and produces live traffic updates

def simulate_gps_stream(n_points=50, route_center=(40.75, -73.98), jitter=0.01):
    """Yield synthetic GPS points along a route near route_center for demo."""
    lat0, lon0 = route_center
    for i in range(n_points):
        # small random walk around center
        lat = lat0 + random.uniform(-jitter, jitter)
        lon = lon0 + random.uniform(-jitter, jitter)
        # simulate speed varying by time of day / random
        now = datetime.now()
        hour = now.hour
        if 7 <= hour <= 9 or 16 <= hour <= 18:
            speed = random.uniform(3.0, 10.0)  # m/s (slower)
        else:
            speed = random.uniform(8.0, 16.0)  # m/s
        yield {"lat": lat, "lon": lon, "speed_mps": speed, "timestamp": now}
        time.sleep(0.2)  # short pause to simulate streaming (adjust or remove in real system)

def predict_travel_time(features, trained_model=model):
    """Return predicted travel time in seconds and a congestion label."""
    X = np.array([[features["segment_id"], features["hour"], features["dow"],
                   features["incident"], features["seg_length_m"], features["avg_speed_mps"]]])
    pred_s = float(trained_model.predict(X)[0])
    # Define simple congestion thresholds (customize)
    if pred_s > 80:
        label = "Heavy Congestion"
    elif pred_s > 45:
        label = "Moderate Congestion"
    else:
        label = "Free Flow"
    return pred_s, label

def run_real_time_monitoring(gps_source, model=model):
    print("Starting real-time traffic monitor. Ctrl+C to stop.\n")
    try:
        for gps_point in gps_source:
            features = extract_features_from_gps(gps_point)
            pred_time_s, congestion_label = predict_travel_time(features, model)
            seg_id = features["segment_id"]
            dist_m = features["distance_to_segment_m"]
            now = gps_point["timestamp"].strftime("%Y-%m-%d %H:%M:%S")
            # Basic textual dashboard
            print(f"[{now}] Segment {seg_id} | Dist to seg: {dist_m:.0f} m | Speed: {gps_point['speed_mps']:.1f} m/s")
            print(f"   Predicted travel time: {pred_time_s:.1f} s → {congestion_label}")
            # Simple alert rules
            if congestion_label == "Heavy Congestion":
                print("   ⚠️ ALERT: Heavy congestion detected — consider rerouting or delaying trip.")
            elif congestion_label == "Moderate Congestion":
                print("   ℹ️ Moderate congestion; expect delays.")
            else:
                print("   ✅ Traffic is flowing smoothly.")
            print("-" * 60)
    except KeyboardInterrupt:
        print("Real-time monitoring stopped by user.")

if __name__ == "__main__":
    # For a demo run we use the simulated GPS stream. Replace simulate_gps_stream(...) with your real feed.
    gps_feed = simulate_gps_stream(n_points=80)
    run_real_time_monitoring(gps_feed)
