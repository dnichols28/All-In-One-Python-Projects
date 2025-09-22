import turtle
import threading
from datetime import datetime
import time

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Real-Time Analog Wall Clock")
screen.setup(width=600, height=600)
screen.tracer(0)

def draw_clock_face():
    frame = turtle.Turtle()
    frame.hideturtle()
    frame.speed(0)
    frame.color("white")
    frame.pensize(5)

    # Draw outer circle
    frame.penup()
    frame.goto(0, -250)
    frame.pendown()
    frame.circle(250)

    # Draw hour markings (numbers)
    frame.penup()
    frame.color("cyan")
    for hour in range(1, 13):
        angle = 30 * hour
        x = 200 * turtle.cos(turtle.radians(angle - 90))
        y = 200 * turtle.sin(turtle.radians(angle - 90))
        frame.goto(x, y)
        frame.write(str(hour), align="center", font=("Arial", 18, "bold"))

    # AM/PM Indicator position
    frame.goto(0, 180)
    frame.color("white")
    frame.write("AM/PM", align="center", font=("Arial", 12, "italic"))

# Global hands
second_hand = turtle.Turtle()
minute_hand = turtle.Turtle()
hour_hand = turtle.Turtle()

for hand in [second_hand, minute_hand, hour_hand]:
    hand.shape("arrow")
    hand.speed(0)
    hand.color("white")
    hand.pensize(2)
    hand.penup()
    hand.goto(0, 0)
    hand.pendown()

def update_hand(hand, length, angle, color):
    hand.reset()
    hand.hideturtle()
    hand.speed(0)
    hand.color(color)
    hand.pensize(3 if color != "red" else 2)
    hand.penup()
    hand.goto(0, 0)
    hand.setheading(90)  # Point upwards
    hand.right(angle)
    hand.pendown()
    hand.forward(length)

def update_second_hand():
    while True:
        now = datetime.now()
        second = now.second
        angle = 6 * second  # 360° / 60s
        update_hand(second_hand, 120, angle, "red")
        screen.update()
        time.sleep(1)

def update_minute_hand():
    while True:
        now = datetime.now()
        minute = now.minute
        second = now.second
        angle = 6 * minute + 0.1 * second  # Smooth transition
        update_hand(minute_hand, 100, angle, "blue")
        screen.update()
        time.sleep(1)

def update_hour_hand():
    while True:
        now = datetime.now()
        hour = now.hour % 12
        minute = now.minute
        angle = 30 * hour + 0.5 * minute  # 360° / 12hr
        update_hand(hour_hand, 70, angle, "green")
        screen.update()
        time.sleep(1)
def update_am_pm():
    label = turtle.Turtle()
    label.hideturtle()
    label.color("orange")
    label.penup()
    label.goto(0, 160)
    
    while True:
        now = datetime.now()
        am_pm = "AM" if now.hour < 12 else "PM"
        label.clear()
        label.write(am_pm, align="center", font=("Arial", 16, "bold"))
        screen.update()
        time.sleep(60)  # Update every minute
def start_clock():
    draw_clock_face()

    # Start threads
    threading.Thread(target=update_second_hand, daemon=True).start()
    threading.Thread(target=update_minute_hand, daemon=True).start()
    threading.Thread(target=update_hour_hand, daemon=True).start()
    threading.Thread(target=update_am_pm, daemon=True).start()

    screen.mainloop()

# Run the clock
if __name__ == "__main__":
    start_clock()
