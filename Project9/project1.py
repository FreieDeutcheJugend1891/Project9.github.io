import turtle 


def sonne(x, y, width, color):
    "Function to draw sun"
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.color(color)
    turtle.begin_fill()
    turtle.circle(width)
    turtle.end_fill()
    
def draw_grass(x, y, wide, tall, color):
    "Function to draw grass"
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown
    turtle.color(color)
    turtle.begin_fill()
    for i in range(2):
        turtle.forward(wide)
        turtle.right(90)
        turtle.forward(tall)
        turtle.right(90)
    turtle.end_fill()

def draw_rectangle(x, y, width, height, color):
    "Function to draw house walls"
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.color(color)
    turtle.begin_fill()
    for i in range(2):
        turtle.forward(width)
        turtle.left(90)
        turtle.forward(height)
        turtle.left(90)
    turtle.end_fill()


def draw_triangle(x, y, side_length, color):
    "function to draw house roof."
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.color(color)
    turtle.begin_fill()
    for i in range(3):
        turtle.forward(side_length)
        turtle.left(120)
    turtle.end_fill()


turtle.bgcolor("sky blue")

turtle.speed("fast")
turtle.hideturtle()

"Hier kommt die Sonne"
sonne(-200, 200, 60, "yellow")
"Grass being made"
draw_grass(-400, -100, 800, 400, "green")
"House being built"
draw_rectangle(-100, -100, 200, 150, "crimson")
draw_triangle(-100, 50, 200, "saddle brown")
draw_rectangle(-25, -100, 50, 80, "sienna")

turtle.done()