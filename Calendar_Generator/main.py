import tkinter as tk
from tkinter import messagebox
import calendar

APP_TITLE = "Simple Calendar App"
MAIN_BG_COLOR = "#f0f0f0"
CALENDAR_BG_COLOR = "#ffffff"
FONT_TITLE = ("Helvetica", 14, "bold")
FONT_TEXT = ("Courier", 10)
WINDOW_WIDTH = 300
WINDOW_HEIGHT = 150

def create_main_window():
    window = tk.Tk()
    window.title(APP_TITLE)
    window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    window.configure(bg=MAIN_BG_COLOR)

    return window
