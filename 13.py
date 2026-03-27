import turtle

L = 'Plum'
M = 'MediumOrchid'
D = 'DarkOrchid'


def draw_triangle_by_coords(p1, p2, p3, color):
    """
    p1, p2, p3 это кортежи с координатами (x, y) для каждой из трех вершин.
    """
    turtle.up()
    turtle.goto(p1)
    turtle.down()

    turtle.fillcolor(color)
    turtle.begin_fill()

    turtle.goto(p2)
    turtle.goto(p3)
    turtle.goto(p1)
    turtle.end_fill()


def draw_square(x, y, size, split_type, color1, color2):
    """
    x, y - координаты левого верхнего угла квадрата
    split_type - направление разреза: 1 это '\', 2 это '/'
    color1, color2 - цвета треугольников
    """

    # точные координаты всех 4-х углов квадрата
    tl = (x, y)
    tr = (x + size, y)
    bl = (x, y - size)
    br = (x + size, y - size)

    turtle.pencolor("white")
    turtle.pensize(2)

    if split_type == 1:
        draw_triangle_by_coords(tl, bl, br, color1)

        draw_triangle_by_coords(tl, tr, br, color2)

    else:
        # Разрез диагональю '/'
        draw_triangle_by_coords(tr, tl, bl, color1)

        draw_triangle_by_coords(bl, br, tr, color2)


def draw_pattern():
    turtle.setup(650, 650)
    turtle.title("Кафельная плитка")
    turtle.bgcolor("white")

    turtle.speed(0)

    size = 70

    grid = [
        [(1, M, D), (1, D, M), (1, M, L), (2, L, M), (2, M, D), (2, D, M)],
        [(1, L, M), (1, M, D), (1, D, M), (2, M, D), (2, D, M), (2, M, L)],
        [(1, M, L), (1, L, M), (1, M, D), (2, D, M), (2, M, L), (2, L, M)],
        [(2, M, L), (2, L, M), (2, M, D), (1, D, M), (1, M, L), (1, L, M)],
        [(2, L, M), (2, M, D), (2, D, M), (1, M, D), (1, D, M), (1, M, L)],
        [(2, M, D), (2, D, M), (2, M, L), (1, L, M), (1, M, D), (1, D, M)],
    ]

    # Координаты для старта (левый верхний угол)
    start_x = -(size * 3)
    start_y = (size * 3)

    for row in range(6):
        for col in range(6):
            x = start_x + (col * size)
            y = start_y - (row * size)

            split_type, color1, color2 = grid[row][col]

            draw_square(x, y, size, split_type, color1, color2)


    turtle.done()


if __name__ == '__main__':
    draw_pattern()