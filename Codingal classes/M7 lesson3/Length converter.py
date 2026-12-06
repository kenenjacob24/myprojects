import tkinter as tk

# Create window
window = tk.Tk()
window.geometry("400x400")
window.title("Length Converter App")

# Heading
label = tk.Label(window, text="Inches to Centimeters")
label.pack()

# Ask for inches
label1 = tk.Label(window, text="Enter length in inches:")
label1.pack()

entry = tk.Entry(window)
entry.pack()

# Convert function
def convert():
    inches = float(entry.get())
    cm = inches * 2.54
    result.config(text=str(cm) + " centimeters")

# Button
button = tk.Button(window, text="Convert", command=convert)
button.pack()

# Show result
result = tk.Label(window, text="")
result.pack()

window.mainloop()