import tkinter as tk

# Create window
window = tk.Tk()
window.title("Length Converter App")
window.geometry("400x400")

# Password input
tk.Label(window, text="Enter Password:").pack(pady=10)

password_entry = tk.Entry(window, show="*")
password_entry.pack()

# Check password strength
def check_password():
    password = password_entry.get()
    length = len(password)

    if length <= 5:
        strength = "Weak"
        color = "red"
    elif length <= 8:
        strength = "Medium"
        color = "yellow"
    elif length <= 12:
        strength = "Strong"
        color = "lightgreen"
    else:
        strength = "Very Strong"
        color = "darkgreen"

    result.config(text=strength, bg=color)

# Button
tk.Button(window, text="Check Strength", command=check_password).pack(pady=20)

# Result
result = tk.Label(window, text="", width=20)
result.pack()

window.mainloop()
