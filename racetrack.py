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
# | WhatIs.......: RaceTrack - Class
# +----------------------------------------------------------------------------+

# ------------------------- Libraries -------------------------
from turtle import Turtle

# ------------------------- Classes -------------------------
class Racetrack(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.polygon_edge = None
        self.polygon_middle = None
        self.polygon_inner = None
        
    def draw_track(self):
        self.penup()
        self.goto(x=0, y=-240)
        self.pendown()
        self.pencolor("LightSeaGreen")
        self.pensize(120)

        self.begin_poly()
        self.right(0)
        self.forward(410)
        self.circle(100, 100)
        self.forward(240)
        self.circle(100, 120)
        self.forward(120)
        self.setheading(40)
        self.circle(100, -90)
        self.setheading(120)
        self.circle(100, 90)
        self.forward(397)
        self.circle(100, 150)
        self.forward(360)
        self.end_poly()
        self.polygon_middle = self.get_poly()

        self.pencolor("blue")
        self.pendown()
        self.pensize(5)
        for i in self.polygon_middle:
            self.goto(x=i[0], y=i[1])
        self.penup()

        self.begin_poly()
        self.pencolor("orange")
        self.goto(x=0, y=-300)
        self.pendown()
        self.pensize(5)
        self.right(0)
        self.forward(410)
        self.circle(160, 100)
        self.forward(240)
        self.circle(160, 120)
        self.forward(120)
        self.setheading(40)
        self.circle(40, -90)
        self.setheading(120)
        self.circle(150, 90)
        self.forward(408)
        self.circle(160, 150)
        self.forward(360)
        self.penup()
        self.end_poly()
        self.polygon_edge = self.get_poly()

        self.begin_poly()
        self.pencolor("purple")
        self.goto(x=0, y=-180)
        self.pendown()
        self.pensize(5)
        self.right(0)
        self.forward(410)
        self.circle(40, 100)
        self.forward(240)
        self.circle(40, 120)
        self.forward(120)
        self.setheading(40)
        self.circle(160, -90)
        self.setheading(120)
        self.circle(50, 90)
        self.forward(385)
        self.circle(40, 150)
        self.forward(360)
        self.penup()
        self.end_poly()
        self.polygon_inner = self.get_poly()

