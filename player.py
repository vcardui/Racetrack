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
# | Last update..: May 9th, 2026
# | WhatIs.......: Player - Class
# +----------------------------------------------------------------------------+

# ------------------------- Libraries -------------------------
from turtle import Turtle

# ------------------------- Variables -------------------------
STARTING_POSITION = (0, -240)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280
HEADING = 0

# ------------------------- Classes -------------------------
class Player(Turtle):

    def __init__(self):
        super().__init__()
        self.start = STARTING_POSITION
        self.direction = HEADING

        self.shape("turtle")
        self.penup()
        self.color("green")
        self.setheading(self.direction)
        self.goto(self.start)
        self.speed("fastest")

    def up(self):
        self.forward(MOVE_DISTANCE)

    def down(self):
        self.backward(MOVE_DISTANCE)

    def left(self):
        self.direction += 15
        self.setheading(self.direction)

    def right(self):
        self.direction -= 15
        self.setheading(self.direction)