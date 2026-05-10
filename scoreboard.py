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
# | WhatIs.......: Scoreboard - Class
# +----------------------------------------------------------------------------+

# ------------------------- Libraries -------------------------
from turtle import Turtle

# ------------------------- Variables -------------------------
ALIGNMENT = 'center'
FONT = ("Courier", 24, "normal")

# ------------------------- Classes -------------------------
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.on_track = True
        self.hideturtle()
        self.penup()
        self.goto(-230,270)
        self.pencolor("black")
        self.write(f"Status: {self.on_track}", align=ALIGNMENT, font=FONT)

    def show_status(self, status):
        self.on_track = status
        self.clear()

        if self.on_track:
            self.pencolor("green")
        else:
            self.pencolor("orange")
        self.write(f"Status: {self.on_track}", align=ALIGNMENT, font=FONT)