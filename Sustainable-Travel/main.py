 # requirements: flask, scikit-learn, requests, numpy
import requests
from flask import Flask, request, jsonify
from sklearn.ensemble import RandomForestClassifier
import numpy as np
import json

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

def fetch_travel_options(origin, destination):
    """
    Simulate integration with a travel API like Google Maps or Rome2Rio.
    Real implementation would use their SDK or HTTP API.
    """
    # Mocked travel options
    return [
        {"mode": "flight", "duration": 120, "distance_km": 800},
        {"mode": "train", "duration": 300, "distance_km": 850},
        {"mode": "bus", "duration": 420, "distance_km": 860},
    ]
def calculate_emissions(option):
    """
    Calculate estimated CO2 emissions in kg based on transport mode and distance.
    """
    emissions_per_km = {
        "flight": 0.255,
        "train": 0.041,
        "bus": 0.105,
        "car": 0.192,
    }
    mode = option["mode"]
    distance = option["distance_km"]
    emission = emissions_per_km.get(mode, 0.1) * distance
    return round(emission, 2)

def recommend_sustainable_option(travel_data):
    """
    Uses a simple ML model to recommend the most sustainable travel mode.
    """
    # Features: [duration, distance_km]
    X = np.array([
        [120, 800],   # flight
        [300, 850],   # train
        [420, 860],   # bus
    ])
    y = ['no', 'yes', 'yes']  # "yes" if sustainable

    model = RandomForestClassifier()
    model.fit(X, y)

    test_data = [[opt['duration'], opt['distance_km']] for opt in travel_data]
    predictions = model.predict(test_data)

    for i, option in enumerate(travel_data):
        option["sustainable"] = predictions[i]
    return travel_data

@app.route('/api/plan', methods=['POST'])
def plan_trip():
    data = request.json
    origin = data.get("origin")
    destination = data.get("destination")

    if not origin or not destination:
        return jsonify({"error": "Missing origin or destination"}), 400

    options = fetch_travel_options(origin, destination)
    
    for opt in options:
        opt["emissions_kg"] = calculate_emissions(opt)

    recommended = recommend_sustainable_option(options)

    return jsonify({
        "origin": origin,
        "destination": destination,
        "options": recommended
    })
def estimate_cost(mode, distance):
    rates = {"flight": 0.15, "train": 0.10, "bus": 0.07}
    return round(rates.get(mode, 0.1) * distance, 2)

def enrich_options(options):
    for opt in options:
        opt["estimated_cost_usd"] = estimate_cost(opt["mode"], opt["distance_km"])
    return options
if __name__ == "__main__":
    app.run(debug=True)
