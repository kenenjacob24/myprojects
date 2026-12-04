import tkinter as tk

# Create window
window = tk.Tk()
window.geometry("400x300")
window.title("Getting Started with Widgets")

# Description
label = tk.Label(window, text="Multiply Two Numbers")
label.pack()

# First number
label1 = tk.Label(window, text="Enter first number:")
label1.pack()

entry1 = tk.Entry(window)
entry1.pack()

# Second number
label2 = tk.Label(window, text="Enter second number:")
label2.pack()

entry2 = tk.Entry(window)
entry2.pack()

# Calculate function
def calculate():
    num1 = int(entry1.get())
    num2 = int(entry2.get())

    result = num1 * num2
    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, result)

# Button
button = tk.Button(window, text="Multiply", command=calculate)
button.pack()

# Result box
result_box = tk.Text(window, height=2, width=15)
result_box.pack()

window.mainloop()