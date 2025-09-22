 # requirements: flask, scikit-learn, requests, numpy
import requests
from flask import Flask, request, jsonify
from sklearn.ensemble import RandomForestClassifier
import numpy as np
import json

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False
