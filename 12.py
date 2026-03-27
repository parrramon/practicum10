import turtle
import math


def square(x, y, a, color, angle=0):
    turtle.up()
    turtle.setposition(x, y)
    turtle.setheading(angle)
    turtle.down()
    turtle.fillcolor(color)
    turtle.begin_fill()
    for _ in range(4):
        turtle.forward(a)
        turtle.right(90)
    turtle.end_fill()


def circle(x, y, radius, color):
    turtle.pu()
    turtle.goto(x, y - radius)
    turtle.setheading(0)
    turtle.pd()
    turtle.fillcolor(color)
    turtle.begin_fill()
    turtle.circle(radius)
    turtle.end_fill()


def rhombus(x, y, height, angle, color):
    turtle.pu()
    turtle.goto(x, y)
    turtle.setheading(180 - angle)
    turtle.pd()
    turtle.fillcolor(color)
    turtle.begin_fill()
    for i in range(2):
        turtle.forward(height)
        turtle.right(90)
        turtle.forward(height)
        turtle.right(90)
    turtle.end_fill()


def draw_tile(x, y, size):

    square(x, y, size, 'black')

    # frame of 6 pixels
    border = 6
    white_size = size - (border * 2)
    square(x + border, y - border, white_size, 'LightSteelBlue')

    rhombus_bottom_x = x + (size / 2)
    rhombus_bottom_y = y - size + border
    rhombus_side = (white_size / 2) * math.sqrt(2)
    rhombus(rhombus_bottom_x, rhombus_bottom_y, rhombus_side, 45, 'PaleVioletRed')

    center_x = x + (size / 2)
    center_y = y - (size / 2)
    radius = size * 0.20
    circle(center_x, center_y, radius, 'MediumVioletRed')


def draw_classic_canvas():
    CANVAS_WIDTH = 600
    CANVAS_HEIGHT = 600

    turtle.setup(CANVAS_WIDTH, CANVAS_HEIGHT)
    turtle.title('Орнамент')
    turtle.hideturtle()

    turtle.tracer(0)

    tile_size = 100
    cols = int(CANVAS_WIDTH / tile_size)
    rows = int(CANVAS_HEIGHT / tile_size)

    start_x = -(CANVAS_WIDTH / 2)
    start_y = (CANVAS_HEIGHT / 2)

    for row in range(rows):
        for col in range(cols):
            x = start_x + (col * tile_size)
            y = start_y - (row * tile_size)
            draw_tile(x, y, tile_size)

    turtle.update()
    turtle.done()


if __name__ == '__main__':
    draw_classic_canvas()
