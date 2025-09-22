import tkinter as tk
from tkinter import messagebox, simpledialog
import pandas as pd
import numpy as np
import os
import time

DATA_FILE = "students.csv" #file would be uploaded by faculty
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "password123"  # Replace with env var or hashed system in future

# Ensure data file exists
if not os.path.exists(DATA_FILE):
    df = pd.DataFrame(columns=["Roll No", "Name", "DOB", "Address"])
    df.to_csv(DATA_FILE, index=False)