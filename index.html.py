
import turtle
import math
import time
import random

# ==========================================
#       A REALISTIC BOUQUET OF LILIES
# ==========================================

screen = turtle.Screen()
screen.setup(1100, 900)
screen.bgcolor("#fffafd")
screen.title("For Khutso - A Bouquet of Lilies")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)

random.seed(12)

# ------------------------------------------
# COLOUR PALETTE
# ------------------------------------------

WHITE = "#fff9f7"
CREAM = "#fff0e9"
PINK = "#edb5c9"
SOFT_PINK = "#f7d3df"
DARK_PINK = "#d889a8"
GREEN = "#416b49"
LIGHT_GREEN = "#759b69"
DARK_GREEN = "#294f38"
VEIN = "#d995ad"
YELLOW = "#dcae39"
BROWN = "#85532d"


def refresh():
    screen.update()


# ------------------------------------------
# BEZIER CURVE CALCULATIONS
# ------------------------------------------

def bezier(p0, p1, p2, p3, steps=25):

    points = []

    for i in range(steps + 1):

        u = i / steps
        v = 1 - u

        x = (
            v**3 * p0[0]
            + 3 * v**2 * u * p1[0]
            + 3 * v * u**2 * p2[0]
            + u**3 * p3[0]
        )

        y = (
            v**3 * p0[1]
            + 3 * v**2 * u * p1[1]
            + 3 * v * u**2 * p2[1]
            + u**3 * p3[1]
        )

        points.append((x, y))

    return points


# ------------------------------------------
# COORDINATE ROTATION
# ------------------------------------------

def transform(x, y, cx, cy, angle, scale):

    a = math.radians(angle)

    rx = x * math.cos(a) - y * math.sin(a)
    ry = x * math.sin(a) + y * math.cos(a)

    return (
        cx + rx * scale,
        cy + ry * scale
    )


# ------------------------------------------
# DRAW A REALISTIC LILY PETAL
# ------------------------------------------

def draw_petal(cx, cy, angle, scale, colour):

    length = 105
    width = 36

    upper = bezier(
        (0, 0),
        (length * 0.25, width * 1.05),
        (length * 0.78, width * 0.90),
        (length, 0)
    )

    lower = bezier(
        (length, 0),
        (length * 0.78, -width * 0.90),
        (length * 0.25, -width * 1.05),
        (0, 0)
    )

    shape = upper + lower

    t.penup()

    first = transform(
        shape[0][0], shape[0][1],
        cx, cy, angle, scale
    )

    t.goto(first)
    t.pendown()

    t.color("#e4b5c4", colour)
    t.begin_fill()

    for px, py in shape[1:]:

        pos = transform(
            px, py, cx, cy, angle, scale
        )

        t.goto(pos)

    t.goto(first)
    t.end_fill()
    t.penup()

    # Fine central vein
    vein_points = bezier(
        (5, 0),
        (length * 0.3, 2),
        (length * 0.7, 1),
        (length * 0.94, 0)
    )

    t.pensize(1.2)
    t.pencolor(VEIN)

    t.penup()

    for i, (px, py) in enumerate(vein_points):

        pos = transform(
            px, py, cx, cy, angle, scale
        )

        if i == 0:
            t.goto(pos)
            t.pendown()
        else:
            t.goto(pos)

    t.penup()

    # Pink markings
    for distance in [20, 29, 38, 47]:

        for side in [-1, 1]:

            px = distance
            py = side * random.uniform(5, 15)

            pos = transform(
                px, py, cx, cy, angle, scale
            )

            t.goto(pos)
            t.dot(
                random.uniform(2, 4) * scale,
                DARK_PINK
            )


# ------------------------------------------
# DRAW LILY STAMENS
# ------------------------------------------

def draw_stamens(cx, cy, scale):

    directions = [-65, -35, 0, 35, 65]

    for angle in directions:

        length = random.uniform(29, 45) * scale

        end_x = cx + math.cos(
            math.radians(angle)
        ) * length

        end_y = cy + math.sin(
            math.radians(angle)
        ) * length

        t.penup()
        t.goto(cx, cy)
        t.pendown()

        t.pensize(2 * scale)
        t.pencolor("#a5a18b")
        t.goto(end_x, end_y)

        # Brown pollen
        t.penup()
        t.goto(end_x, end_y)
        t.dot(9 * scale, BROWN)
        t.dot(4 * scale, "#c58a3e")

    # Central pistil
    t.penup()
    t.goto(cx, cy)
    t.pendown()

    t.pensize(2 * scale)
    t.pencolor(LIGHT_GREEN)
    t.goto(cx, cy + 36 * scale)

    t.penup()
    t.goto(cx, cy + 36 * scale)
    t.dot(8 * scale, YELLOW)


# ------------------------------------------
# DRAW A COMPLETE LILY
# ------------------------------------------

def draw_lily(cx, cy, scale=1):

    # Back petals
    for angle in [0, 120, 240]:

        draw_petal(
            cx, cy,
            angle,
            scale,
            CREAM
        )

        refresh()

    # Front petals
    for angle in [60, 180, 300]:

        draw_petal(
            cx, cy,
            angle,
            scale,
            WHITE
        )

        refresh()

    # Pink shading at centre
    t.penup()
    t.goto(cx, cy)
    t.dot(23 * scale, SOFT_PINK)

    t.goto(cx, cy)
    t.dot(10 * scale, YELLOW)

    # Stamens
    draw_stamens(cx, cy, scale)

    refresh()


# ------------------------------------------
# DRAW GREEN LEAVES
# ------------------------------------------

def draw_leaf(cx, cy, angle, scale=1):

    length = 135
    width = 22

    upper = bezier(
        (0, 0),
        (length * 0.3, width),
        (length * 0.75, width * 0.8),
        (length, 0)
    )

    lower = bezier(
        (length, 0),
        (length * 0.75, -width * 0.8),
        (length * 0.3, -width),
        (0, 0)
    )

    points = upper + lower

    t.penup()

    start = transform(
        points[0][0], points[0][1],
        cx, cy, angle, scale
    )

    t.goto(start)
    t.pendown()

    t.color(DARK_GREEN, GREEN)
    t.begin_fill()

    for px, py in points[1:]:

        t.goto(
            transform(
                px, py, cx, cy, angle, scale
            )
        )

    t.goto(start)
    t.end_fill()

    # Leaf vein
    t.penup()

    t.goto(transform(0, 0, cx, cy, angle, scale))
    t.pendown()

    t.pensize(1.5)
    t.pencolor(LIGHT_GREEN)

    t.goto(
        transform(
            length * 0.9, 0,
            cx, cy, angle, scale
        )
    )

    t.penup()


# ------------------------------------------
# DRAW UNOPENED LILY BUDS
# ------------------------------------------

def draw_bud(cx, cy, angle, scale=1):

    draw_petal(
        cx, cy,
        angle,
        scale * 0.9,
        LIGHT_GREEN
    )

    tip = transform(
        90, 0,
        cx, cy, angle, scale * 0.9
    )

    t.penup()
    t.goto(tip)
    t.dot(10 * scale, SOFT_PINK)


# ------------------------------------------
# FLOWER POSITIONS
# ------------------------------------------

flowers = [

    (-235, 115, 0.88),
    (-120, 205, 0.92),
    (0, 235, 1.08),
    (125, 195, 0.95),
    (235, 115, 0.88),
    (-15, 75, 0.82)

]


# ------------------------------------------
# DRAW STEMS
# ------------------------------------------

for x, y, scale in flowers:

    t.penup()
    t.goto(0, -230)
    t.pendown()

    t.pensize(5)
    t.pencolor(GREEN)

    t.goto(x, y - 25)

    t.penup()

    refresh()
    time.sleep(0.12)


# ------------------------------------------
# DRAW BOUQUET LEAVES
# ------------------------------------------

leaves = [

    (-25, -170, 145, 1.1),
    (20, -180, 35, 1.15),
    (-85, -125, 165, 0.9),
    (70, -115, 20, 1.0),
    (-145, -90, 155, 0.9),
    (125, -80, 25, 0.9),
    (-45, -65, 120, 0.75),
    (45, -70, 60, 0.75)

]

for leaf in leaves:

    draw_leaf(*leaf)
    refresh()


# ------------------------------------------
# DRAW EXTRA BUDS
# ------------------------------------------

draw_bud(-175, 165, 130, 0.8)
draw_bud(175, 170, 50, 0.8)

refresh()


# ------------------------------------------
# DRAW ALL LILIES
# ------------------------------------------

for x, y, scale in flowers:

    draw_lily(x, y, scale)

    time.sleep(0.18)


# ------------------------------------------
# BOUQUET RIBBON
# ------------------------------------------

t.penup()
t.goto(-35, -210)
t.pendown()

t.pensize(4)
t.pencolor("#d889a8")

t.goto(0, -235)
t.goto(35, -210)

t.penup()


# ------------------------------------------
# PERSONAL MESSAGE
# ------------------------------------------

t.goto(0, -330)
t.color("#765466")

t.write(
    "Stop drinking mimosa, Khutso Maredi",
    align="center",
    font=("Arial", 19, "italic", "bold")
)

t.goto(0, -375)
t.color(DARK_PINK)

t.write(
    " As promised ❤️🌸",
    align="center",
    font=("Arial", 20, "italic", "normal")
)


# ------------------------------------------
# FINAL DISPLAY
# ------------------------------------------

refresh()

screen.mainloop()
