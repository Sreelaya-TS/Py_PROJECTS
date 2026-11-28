#from turtle import *
from turtle import Turtle, Screen
import time

t = Turtle()

screen = t.screen
start = t.pos()
screen.tracer(0)
t.hideturtle()
screen.bgcolor("blue")

for i in range(7):
    with screen.no_animation():

        t.clear()
        t.color("pink")
        t.begin_fill()
        t.circle(30)
        t.end_fill()
        start += (0,20)
        t.penup()
        t.goto(start)
        t.pendown()
        screen.update()
        time.sleep(0.2)

for i in range(18):
    with screen.no_animation():

        t.clear()
        t.color("pink")
        t.begin_fill()
        t.circle(20)
        t.end_fill()
        start -= (0,20)
        t.penup()
        t.goto(start)
        t.pendown()
        screen.update()
        time.sleep(0.2)


screen.mainloop()
