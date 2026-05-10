# +----------------------------------------------------------------------------+
# | CARDUI TECH v1.0.0
# +----------------------------------------------------------------------------+
# | Copyright (c) 2026 - 2026, CARDUITECH.COM (www.carduitech.com)
# | Vanessa Reteguín <vanessa@reteguin.com>
# | Released under the MIT license
# | www.carduitech.com/license/
# +----------------------------------------------------------------------------+
# | Author.......: Vanessa Reteguín <vanessa@reteguin.com>
# | First release: May 9th, 2026
# | Last update..: May 10th, 2026
# | WhatIs.......: Racetrack - Main
# +----------------------------------------------------------------------------+

# ------------------------- Libraries -------------------------
import time
from turtle import Screen

# ------------------------- Imports -------------------------
from player import Player
from racetrack import Racetrack
from scoreboard import Scoreboard

from point_in_polygon import cn_PnPoly

# ------------------------- Instances -------------------------
screen = Screen()
racetrack = Racetrack()
player = Player()
scoreboard = Scoreboard()

# --------------------------- Code ----------------------------

# Screen settings
screen.setup(width=1280, height=720)
screen.tracer(0)

screen.listen()
screen.onkey(player.up, "Up")
screen.onkey(player.down, "Down")
screen.onkey(player.left, "Left")
screen.onkey(player.right, "Right")

racetrack.draw_track()

player.hideturtle()
player.goto(player.start)
player.showturtle()

game_is_on = True
while game_is_on:

    time.sleep(0.1)
    screen.update()

    if cn_PnPoly((player.xcor(), player.ycor()), racetrack.polygon_edge) and not cn_PnPoly((player.xcor(), player.ycor()), racetrack.polygon_inner):
        print(f"Estoy adentro :) ({player.xcor()}, {player.ycor()})")
        scoreboard.show_status(True)
    else:
        print("Estoy afuera :(")
        scoreboard.show_status(False)

screen.exitonclick()