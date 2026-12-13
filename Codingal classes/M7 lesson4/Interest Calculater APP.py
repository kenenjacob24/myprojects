import tkinter as tk

# Create window
window = tk.Tk()
window.title("Interest Calculator App")
window.geometry("400x400")

# Principal amount
tk.Label(window, text="Principal Amount:").grid(row=0, column=0, padx=10, pady=10)
principal_entry = tk.Entry(window)
principal_entry.grid(row=0, column=1)

# Time period
tk.Label(window, text="Time (Years):").grid(row=1, column=0, padx=10, pady=10)
time_entry = tk.Entry(window)
time_entry.grid(row=1, column=1)

# Interest rate
tk.Label(window, text="Rate (%):").grid(row=2, column=0, padx=10, pady=10)
rate_entry = tk.Entry(window)
rate_entry.grid(row=2, column=1)

# Calculate interest
def calculate():
    p = float(principal_entry.get())
    t = float(time_entry.get())
    r = float(rate_entry.get())

    simple = (p * t * r) / 100
    compound = p * (1 + r / 100) ** t - p

    result.config(text="Simple Interest: " + str(round(simple, 2)) +
                  "\nCompound Interest: " + str(round(compound, 2)))

# Calculate button
tk.Button(window, text="Calculate", command=calculate).grid(row=3, column=1, pady=20)

# Display results
result = tk.Label(window, text="")
result.grid(row=4, column=0, columnspan=2)

window.mainloop()
