import tkinter as tk
from datetime import date

# Create window
window = tk.Tk()
window.geometry("400x400")
window.title("Age Calculator App")

# Name
tk.Label(window, text="Enter your name:").pack()
name = tk.Entry(window)
name.pack()

# Date
tk.Label(window, text="Enter your birth day:").pack()
day = tk.Entry(window)
day.pack()

# Month
tk.Label(window, text="Enter your birth month:").pack()
month = tk.Entry(window)
month.pack()

# Year
tk.Label(window, text="Enter your birth year:").pack()
year = tk.Entry(window)
year.pack()

# Calculate age
def calculate():
    today = date.today()

    age = today.year - int(year.get())

    if (today.month, today.day) < (int(month.get()), int(day.get())):
       age = age - 1

    result.config(text=name.get() + ", you are " + str(age) + " years old!")

# Button
button = tk.Button(window, text="Calculate Age", command=calculate)
button.pack()

# Result
result = tk.Label(window, text="")
result.pack()

window.mainloop()