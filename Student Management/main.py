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
def add_student():
    df = load_data()
    name = simpledialog.askstring("Input", "Enter student name:")
    dob = simpledialog.askstring("Input", "Enter date of birth (YYYY-MM-DD):")
    address = simpledialog.askstring("Input", "Enter address:")
    if not name or not dob or not address:
        messagebox.showwarning("Invalid Input", "All fields are required.")
        return

    new_roll = 1 if df.empty else int(df["Roll No"].max()) + 1
    new_student = pd.DataFrame([[new_roll, name, dob, address]],
                               columns=["Roll No", "Name", "DOB", "Address"])
    df = pd.concat([df, new_student], ignore_index=True)
    save_data(df)
    messagebox.showinfo("Success", f"Student added with Roll No: {new_roll}")
def update_student():
    df = load_data()
    roll = simpledialog.askinteger("Input", "Enter roll number to update:")
    if roll not in df["Roll No"].values:
        messagebox.showerror("Error", "Roll number not found.")
        return

    index = df[df["Roll No"] == roll].index[0]
    address = simpledialog.askstring("Input", "Enter new address:")
    dob = simpledialog.askstring("Input", "Enter new date of birth (YYYY-MM-DD):")

    if address:
        df.at[index, "Address"] = address
    if dob:
        df.at[index, "DOB"] = dob

    save_data(df)
    messagebox.showinfo("Success", f"Student Roll No {roll} updated.")

def delete_student():
    df = load_data()
    roll = simpledialog.askinteger("Input", "Enter roll number to delete:")
    if roll not in df["Roll No"].values:
        messagebox.showerror("Error", "Roll number not found.")
        return

    df = df[df["Roll No"] != roll]
    save_data(df)
    messagebox.showinfo("Deleted", f"Student Roll No {roll} has been deleted.")
def search_student():
    df = load_data()
    choice = simpledialog.askstring("Search", "Search by 'roll' or 'name'?")
    if choice == "roll":
        roll = simpledialog.askinteger("Input", "Enter roll number:")
        result = df[df["Roll No"] == roll]
    elif choice == "name":
        name = simpledialog.askstring("Input", "Enter name:")
        result = df[df["Name"].str.lower() == name.lower()]
    else:
        messagebox.showerror("Error", "Invalid choice.")
        return

    if result.empty:
        messagebox.showinfo("No Result", "No student found.")
    else:
        messagebox.showinfo("Result", result.to_string(index=False))
def open_main_window():
    root = tk.Tk()
    root.title("Student Management System")
    root.geometry("400x400")

    tk.Label(root, text="Student Management", font=("Arial", 16)).pack(pady=10)

    tk.Button(root, text="Add Student", width=30, command=add_student).pack(pady=5)
    tk.Button(root, text="Update Student Info", width=30, command=update_student).pack(pady=5)
    tk.Button(root, text="Delete Student", width=30, command=delete_student).pack(pady=5)
    tk.Button(root, text="Search Student", width=30, command=search_student).pack(pady=5)
    tk.Button(root, text="Exit", width=30, command=root.destroy).pack(pady=20)

    root.mainloop()

# Start the program
if __name__ == "__main__":
    login_screen()
