import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("white")

# Create a turtle object
star_turtle = turtle.Turtle()
star_turtle.speed(0)  # Fastest speed

# Function to draw a star-like shape
def draw_star(points, size, col):
    angle = 360 / points
    star_turtle.color(col)
    star_turtle.begin_fill()
    for _ in range(points):
        star_turtle.forward(size)
        star_turtle.left(angle)
    star_turtle.end_fill()

# Draw the star pattern
star_turtle.penup()
star_turtle.goto(0, -200)
star_turtle.pendown()

for i in range(36):
    draw_star(3, 200, "yellow")
    star_turtle.left(10)

# Draw the red outlines
star_turtle.color("red")
star_turtle.width(2)
for i in range(36):
    draw_star(3, 200, "red")
    star_turtle.left(10)

# Hide the turtle
star_turtle.hideturtle()

# Keep the window open
turtle.done()
