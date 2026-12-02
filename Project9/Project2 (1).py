'''
Cody rutherford
this scene depicts a house on a piece of grass with a tree and clouds. there is also a sun in the sky.
'''


# loads the Turtle graphics module, which is a built-in library in Python
import turtle
import math

def setup_turtle():
    """Initialize turtle with standard settings"""
    t = turtle.Turtle()
    t.speed(0)  # Fastest speed
    screen = turtle.Screen()
    screen.title("Turtle Graphics Assignment")
    return t, screen


def draw_rectangle(t, width, height, fill_color=None):
    """Draw a rectangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_square(t, size, fill_color=None):
    """Draw a square with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    if fill_color:
        t.end_fill()


def draw_triangle(t, size, fill_color=None):
    """Draw an equilateral triangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    if fill_color:
        t.end_fill()


def draw_circle(t, radius, fill_color=None):
    """Draw a circle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    t.circle(radius)
    if fill_color:
        t.end_fill()


def draw_polygon(t, sides, size, fill_color=None):
    """Draw a regular polygon with given number of sides"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    angle = 360 / sides
    for _ in range(sides):
        t.forward(size)
        t.right(angle)
    if fill_color:
        t.end_fill()

def draw_curve(t, length, curve_factor, segments=10, fill_color=None):
    """
    Draw a curved line using small line segments
    
    Parameters:
    - t: turtle object
    - length: total length of the curve
    - curve_factor: positive for upward curve, negative for downward curve
    - segments: number of segments (higher = smoother curve)
    - fill_color: optional color to fill if creating a closed shape
    """
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
        
    segment_length = length / segments
    # Save the original heading
    original_heading = t.heading()
    
    for i in range(segments):
        # Calculate the angle for this segment
        angle = curve_factor * math.sin(math.pi * i / segments)
        t.right(angle)
        t.forward(segment_length)
        t.left(angle)  # Reset the angle for the next segment
    
    # Reset to original heading
    t.setheading(original_heading)
    
    if fill_color:
        t.end_fill()
        
def jump_to(t, x, y):
    """Move turtle without drawing"""
    t.penup()
    t.goto(x, y)
    t.pendown()


#YOU MUST add function calls in this draw_scence function defintion
# to create your scence (No statements outside of function definiions)


def draw_scene(t):
    """Draw a countryside scene"""

    screen = t.getscreen()
    screen.bgcolor("skyblue")

    # --------------------------
    # Grass
    # --------------------------
    jump_to(t, -400, 0)
    t.setheading(0)
    draw_rectangle(t, 800, 400, "lightgreen")

    # --------------------------
    # Sun
    # --------------------------
    jump_to(t, 220, 180)
    draw_circle(t, 40, "yellow")

    # --------------------------
    # Cloud
    # --------------------------
    jump_to(t, -240, 180)
    draw_circle(t, 20, "white")

    jump_to(t, -215, 190)
    draw_circle(t, 20, "white")

    jump_to(t, -190, 180)
    draw_circle(t, 20, "white")

    # --------------------------
    # House body
    # --------------------------
    jump_to(t, -100, 50)
    t.setheading(0)
    draw_rectangle(t, 200, 150, "tan")

    # --------------------------
    # Roof
    # --------------------------
    jump_to(t, -100, 50)
    t.setheading(0)
    draw_triangle(t, 200, "firebrick")

    # --------------------------
    # Door
    # --------------------------
    jump_to(t, -20, -10)
    t.setheading(0)
    draw_rectangle(t, 40, 90, "brown")

    # --------------------------
    # Left window
    # --------------------------
    jump_to(t, -80, 10)
    t.setheading(0)
    draw_square(t, 40, "lightblue")

    # --------------------------
    # Right window
    # --------------------------
    jump_to(t, 40, 10)
    t.setheading(0)
    draw_square(t, 40, "lightblue")

    # --------------------------
    # Tree trunk
    # --------------------------
    jump_to(t, -250, 30)
    t.setheading(0)
    draw_rectangle(t, 30, 80, "saddlebrown")

    # --------------------------
    # Tree leaves
    # --------------------------
    jump_to(t, -285, 20)
    t.setheading(0)
    draw_triangle(t, 100, "darkgreen")

    jump_to(t, -275, -20)
    t.setheading(0)
    draw_triangle(t, 80, "forestgreen")
    
    
    

# This is the main() function that starts off the execution
def main():
    t, screen = setup_turtle()
    draw_scene(t)
    screen.mainloop()

# if this script is executed, call the main() function
# meaning when is file is run directly
if __name__ == "__main__":
    main()