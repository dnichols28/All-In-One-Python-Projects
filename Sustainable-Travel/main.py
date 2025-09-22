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

