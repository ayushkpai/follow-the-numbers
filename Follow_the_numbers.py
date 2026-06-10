from random import randint

WIDTH = 800
HEIGHT = 800

TITLE = "Follow the Numbers"

dots = []
lines = []

next_dot = 0

for dot in range(30):
    actor = Actor("dot")
    actor.pos = randint(20, WIDTH - 20), randint(20, HEIGHT - 20)
    dots.append(actor)

def draw():
    screen.fill("lightblue")

    number = 1

    for dot in dots:
        screen.draw.text(str(number), (dot.pos[0], dot.pos[1] + 12 ))
        dot.draw()
        number += 1
    for line in lines:
        screen.draw.line(line[0], line[1], (100, 0, 0))

    if next_dot == len(dots):
        screen.draw.text(
            "YOU WIN!",
            center=(WIDTH // 2, HEIGHT // 2),
            fontsize=60,
            color="black"
        )

def on_mouse_down(pos):
    global next_dot, lines

    if dots[next_dot].collidepoint(pos):
        if next_dot:
            lines.append((dots[next_dot - 1].pos, dots[next_dot].pos))

        next_dot += 1
    else:
        lines = []
        next_dot = 0
