import turtle
import math


def draw_tree(t: turtle.Turtle, length: float, angle: float, depth: int) -> None:
    if depth == 0:
        return

    # Draw the trunk
    t.forward(length)

    # Save position and heading before branching
    x, y = t.position()
    heading = t.heading()

    # Draw left branch
    t.left(angle)
    draw_tree(t, length * math.cos(math.radians(angle)), angle, depth - 1)

    # Return to branch point
    t.penup()
    t.setposition(x, y)
    t.setheading(heading)
    t.pendown()

    # Draw right branch
    t.right(angle)
    draw_tree(t, length * math.cos(math.radians(angle)), angle, depth - 1)

    # Return to branch point
    t.penup()
    t.setposition(x, y)
    t.setheading(heading)
    t.pendown()


def main():
    while True:
        try:
            depth = int(input("Enter recursion level (1-10 recommended): "))
            if depth < 1:
                print("Level must be a positive integer.")
            else:
                break
        except ValueError:
            print("Please enter a valid integer.")

    screen = turtle.Screen()
    screen.title(f"Pythagoras Tree - level {depth}")
    screen.bgcolor("white")
    screen.tracer(0)  # disable animation for speed

    t = turtle.Turtle()
    t.speed(0)
    t.left(90)          # point upward
    t.penup()
    t.goto(0, -250)     # start near the bottom center
    t.pendown()
    t.pensize(2)

    draw_tree(t, 120, 45, depth)

    screen.update()
    t.hideturtle()
    screen.mainloop()


if __name__ == "__main__":
    main()
