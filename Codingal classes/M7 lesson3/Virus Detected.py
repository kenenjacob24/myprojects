# Import necessary libraries
from tkinter import *
from tkinter import messagebox

# Setup Tkinter Window
root = Tk()
root.geometry("200x200")

# Function for Displaying Warning message 
# This will be called once the button is clicked
# Messagebox.showwarning("window Name", "stop! Virus Found.")
def msg():
    messagebox.showwarning("Alert", "stop! Virus Found.")

# Adding Button widget to window
button = Button(root,text="scan for Virus", command=msg)
button.place(x=40, y=80)

# Entering main event loop
root.mainloop()
