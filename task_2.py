import turtle


def draw_koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        draw_koch_curve(t, order - 1, size / 3)
        t.left(60)
        draw_koch_curve(t, order - 1, size / 3)
        t.right(120)
        draw_koch_curve(t, order - 1, size / 3)
        t.left(60)
        draw_koch_curve(t, order - 1, size / 3)


def draw_koch_snowflake(order, size=300):
    screen = turtle.Screen()
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)

    t.penup()
    t.goto(-150, 90)
    t.pendown()

    for _ in range(3):
        draw_koch_curve(t, order, size)
        t.right(120)

    turtle.done()


def main():
    level = int(input("Введіть рівень рекурсії (0-5): "))
    draw_koch_snowflake(level)


if __name__ == "__main__":
    main()