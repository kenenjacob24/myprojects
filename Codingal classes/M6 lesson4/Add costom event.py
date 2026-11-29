import turtle

# Create the screen
screen = turtle.Screen()
screen.bgcolor("white")

# Create the first sprite
sprite1 = turtle.Turtle()
sprite1.shape("turtle")
sprite1.color("blue")

# Create the second sprite
sprite2 = turtle.Turtle()
sprite2.shape("turtle")
sprite2.color("red")

sprite1.goto(-100, 0)
sprite2.goto(100, 0)

# Create a custom event
def change_colors():
    sprite1.color("green")
    sprite2.color("purple")

# Press space to trigger the event
screen.listen()
screen.onkey(change_colors, "space")

turtle.done()