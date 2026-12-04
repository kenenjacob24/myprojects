# Import necessary libraries
from tkinter import *

# Create WIndow
window = Tk()
window.title("Event Handler")
window.geometry("100x100")

# Event Handler for keypress
def handle_keypress(event):
    """print the character associated to the key pressed"""
    print(event.char)

# Bind the keypress event to handle_keypress()
window.bind("<KeyPress>", handle_keypress)

# Event handler for button click
def handle_click(event):
    print("\nThe button was clicked!")

button = Button(text="click me!")
button.pack()

# Bind click event to handle_click()
button.bind("<Button-1>", handle_click)

# Start the GUI event loop
window.mainloop()
