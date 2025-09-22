import tkinter as tk
from tkinter import messagebox
import calendar

APP_TITLE = "Simple Calendar App"
MAIN_BG_COLOR = "#f0f0f0"
CALENDAR_BG_COLOR ="#ffffff"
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

def create_widgets(main_window):
    label = tk.Label(main_window, text="Enter Year:", bg=MAIN_BG_COLOR, font=FONT_TITLE)
    label.pack(pady=10)

    year_entry = tk.Entry(main_window, justify='center', font=FONT_TITLE)
    year_entry.pack(pady=5)

    show_button = tk.Button(main_window, text="Show Calendar", command=lambda: show_calendar(year_entry.get()))
    show_button.pack(pady=5)

    exit_button = tk.Button(main_window, text="Exit", command=main_window.destroy)
    exit_button.pack(pady=5)

def show_calendar(year_str):
    if not is_valid_year(year_str):
        messagebox.showerror("Invalid Input", "Please enter a valid year between 1 and 9999.")
        return

    year = int(year_str)
    cal_content = calendar.TextCalendar().formatyear(year)

    # Create new window
    cal_window = tk.Toplevel()
    cal_window.title(f"Calendar for {year}")
    cal_window.configure(bg=CALENDAR_BG_COLOR)
    cal_window.geometry("600x700")

    cal_label = tk.Label(cal_window, text=cal_content, font=FONT_TEXT, bg=CALENDAR_BG_COLOR, justify="left")
    cal_label.pack(padx=10, pady=10, anchor="nw")
    cal_window.grid_rowconfigure(0, weight=1)
    cal_window.grid_columnconfigure(0, weight=1)

    # Add a scrollbar if needed
    canvas = tk.Canvas(cal_window, bg=CALENDAR_BG_COLOR)
    scrollbar = tk.Scrollbar(cal_window, command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    frame = tk.Frame(canvas, bg=CALENDAR_BG_COLOR)
    canvas.create_window((0, 0), window=frame, anchor="nw")

    tk.Label(frame, text=cal_content, font=FONT_TEXT, bg=CALENDAR_BG_COLOR, justify="left").pack(anchor="nw", padx=10, pady=10)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    frame.update_idletasks()
    canvas.config(scrollregion=canvas.bbox("all"))

def main():
    main_window = create_main_window()
    create_widgets(main_window)
    main_window.mainloop()

if __name__ == "__main__":
    main()

