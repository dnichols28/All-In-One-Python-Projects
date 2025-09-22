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
def login_screen():
    login_window = tk.Tk()
    login_window.title("Admin Login")
    login_window.geometry("300x200")

    tk.Label(login_window, text="Username").pack()
    username_entry = tk.Entry(login_window)
    username_entry.pack()

    tk.Label(login_window, text="Password").pack()
    password_entry = tk.Entry(login_window, show="*")
    password_entry.pack()

    def check_login():
        username = username_entry.get()
        password = password_entry.get()
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            login_window.destroy()
            open_main_window()
        else:
            messagebox.showerror("Login Failed", "Incorrect username or password.")

    tk.Button(login_window, text="Login", command=check_login).pack(pady=10)
    login_window.mainloop()
def login_screen():
    login_window = tk.Tk()
    login_window.title("Admin Login")
    login_window.geometry("300x200")

    tk.Label(login_window, text="Username").pack()
    username_entry = tk.Entry(login_window)
    username_entry.pack()

    tk.Label(login_window, text="Password").pack()
    password_entry = tk.Entry(login_window, show="*")
    password_entry.pack()

    def check_login():
        username = username_entry.get()
        password = password_entry.get()
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            login_window.destroy()
            open_main_window()
        else:
            messagebox.showerror("Login Failed", "Incorrect username or password.")

    tk.Button(login_window, text="Login", command=check_login).pack(pady=10)
    login_window.mainloop()
