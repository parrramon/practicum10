import turtle
import random

COLOR_SKY = "#1A1A2E"
COLOR_BACK_CITY = "#282846"
COLOR_FRONT_CITY = "#12121A"
COLOR_WINDOW = "#FFD700"

def draw_rectangle(x, y, width, height, color):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.pencolor(color)
    turtle.fillcolor(color)
    turtle.begin_fill()
    for _ in range(2):
        turtle.forward(width)
        turtle.left(90)
        turtle.forward(height)
        turtle.left(90)
    turtle.end_fill()


def draw_triangle_roof(x, y, width, height, color):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.pencolor(color)
    turtle.fillcolor(color)
    turtle.begin_fill()
    turtle.goto(x + width / 2, y + height)
    turtle.goto(x + width, y)
    turtle.goto(x, y)
    turtle.end_fill()


def draw_random_windows(start_x, start_y, b_width, b_height):
    window_w = 8
    window_h = 12
    spacing = 15

    cols = int(b_width / spacing) - 1
    rows = int(b_height / spacing) - 1

    for row in range(rows):
        for col in range(cols):
            # 30% шанс, что именно это окно будет гореть
            if random.random() > 0.7:
                win_x = start_x + 10 + (col * spacing)
                win_y = start_y + 10 + (row * spacing)
                draw_rectangle(win_x, win_y, window_w, window_h, COLOR_WINDOW)


def draw_stars(amount):
    turtle.color("white")
    for _ in range(amount):
        x = random.randint(-400, 400)
        y = random.randint(50, 300)
        turtle.penup()
        turtle.goto(x, y)
        turtle.pendown()
        turtle.dot(random.randint(1, 3))


def draw_flat_building(x, y, width, height, color, has_windows):
    draw_rectangle(x, y, width, height, color)
    if has_windows:
        draw_random_windows(x, y, width, height)


def draw_roof_building(x, y, width, height, color, has_windows):
    draw_rectangle(x, y, width, height, color)
    draw_triangle_roof(x, y + height, width, 40, color)
    if has_windows:
        draw_random_windows(x, y, width, height)


def main():
    turtle.setup(800, 600)
    turtle.bgcolor(COLOR_SKY)
    turtle.title("Ночной город")

    turtle.tracer(0)
    turtle.hideturtle()

    draw_stars(80)

    turtle.penup()
    turtle.goto(-200, 180)
    turtle.color("#F4D03F")
    turtle.begin_fill()
    turtle.circle(40)
    turtle.end_fill()


    y_back = -150
    draw_flat_building(-400, y_back, 90, 200, COLOR_BACK_CITY, False)
    draw_roof_building(-310, y_back, 80, 150, COLOR_BACK_CITY, False)
    draw_flat_building(-230, y_back, 70, 250, COLOR_BACK_CITY, False)
    draw_flat_building(-160, y_back, 100, 100, COLOR_BACK_CITY, False)
    draw_roof_building(-60, y_back, 80, 280, COLOR_BACK_CITY, False)
    draw_flat_building(20, y_back, 60, 120, COLOR_BACK_CITY, False)
    draw_roof_building(80, y_back, 90, 220, COLOR_BACK_CITY, False)
    draw_flat_building(170, y_back, 80, 160, COLOR_BACK_CITY, False)
    draw_flat_building(250, y_back, 100, 260, COLOR_BACK_CITY, False)
    draw_roof_building(350, y_back, 50, 180, COLOR_BACK_CITY, False)


    y_front = -300
    draw_roof_building(-400, y_front, 80, 270, COLOR_FRONT_CITY, True)
    draw_flat_building(-320, y_front, 70, 200, COLOR_FRONT_CITY, True)
    draw_flat_building(-250, y_front, 60, 310, COLOR_FRONT_CITY, True)
    draw_roof_building(-190, y_front, 80, 230, COLOR_FRONT_CITY, True)
    draw_flat_building(-110, y_front, 90, 170, COLOR_FRONT_CITY, True)
    draw_roof_building(-20, y_front, 70, 300, COLOR_FRONT_CITY, True)
    draw_flat_building(50, y_front, 80, 210, COLOR_FRONT_CITY, True)
    draw_flat_building(130, y_front, 60, 250, COLOR_FRONT_CITY, True)
    draw_roof_building(190, y_front, 90, 190, COLOR_FRONT_CITY, True)
    draw_flat_building(280, y_front, 70, 330, COLOR_FRONT_CITY, True)
    draw_roof_building(350, y_front, 50, 240, COLOR_FRONT_CITY, True)

    turtle.update()
    turtle.done()


if __name__ == '__main__':
    main()