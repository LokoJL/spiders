import pgzrun
from random import randint
from time import time

WIDTH = 800
HEIGHT = 600
TITLE = "satellites"

satellites = []
lines = []
nextsatellite = 0

gameover = False
starttime = 0
satellite_total = 10


def create_satellites():
    global starttime
    for _ in range(satellite_total):
        satellite = Actor("satellite")
        satellite.pos = randint(40, WIDTH - 40), randint(40, HEIGHT - 40)
        satellites.append(satellite)
    starttime = time()


def draw():
    global gameover

    # ---- GAME OVER SCREEN ----
    if gameover:
        screen.fill("blue")
        screen.draw.text("Game Over, you ran out of time.",
                         center=(400, 300), color="red", fontsize=75)
        return

    # ---- BACKGROUND ----
    screen.blit("/Users/apple/Desktop/python 2/satellite/images/galaxy.webp", (0, 0))

    # ---- SATELLITES + BLUE NUMBERS ----
    number = 1
    for sat in satellites:
        screen.draw.text(
            str(number),
            (sat.x - 10, sat.y + 30),
            fontsize=40,
            color="blue"
        )
        sat.draw()
        number += 1

    # ---- CONNECTION LINES ----
    for line in lines:
        screen.draw.line(line[0], line[1], (255, 255, 255))

    # ---- TIMER ----
    totaltime = time() - starttime
    screen.draw.text(str(round(totaltime, 1)), (10, 10), fontsize=30)


def update():
    global gameover
    # End the game after 120 seconds
    if time() - starttime >= 120:
        gameover = True


def on_mouse_down(pos):
    global nextsatellite, lines

    if nextsatellite < satellite_total:
        if satellites[nextsatellite].collidepoint(pos):
            # Connect to previous satellite
            if nextsatellite > 0:
                lines.append(
                    (satellites[nextsatellite - 1].pos, satellites[nextsatellite].pos)
                )
            nextsatellite += 1
        else:
            # Reset if wrong satellite clicked
            lines = []
            nextsatellite = 0


create_satellites()
pgzrun.go()
