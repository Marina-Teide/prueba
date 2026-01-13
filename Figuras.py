#from turtle import *
import turtle
import time

#bgcolor("green")
t = turtle.Turtle()    # Crea un objeto tortuga llamado t que puedes controlar
#t.shape()
#t.shape("turtle")
t.hideturtle()

t.color("green")
t.pencolor("blue")

t.pensize(3)
t.begin_fill()
t.speed(1)
t.circle(80)
t.end_fill()

time.sleep(3)

t.clear()
time.sleep(1)

t.penup()
t.goto(150, 0)
t.pendown()

for _ in range(4):
    t.forward(100)
    t. right(90)

t.penup()
t.goto(150, 100)
t.pendown()

for c in ['red', 'green', 'blue', 'yellow']:
    t.color(c)
    t.forward(75)
    t.left(90)

t.penup()
t.goto(-100, 0)
t.pendown()

for _ in range(3):
    t.forward(100)
    t.left(120) 

t.penup()
t.goto(-150, 100)
t.pendown()

def poligono (n, side):
    turn = 360/n
    for _ in range(n):
        t.forward(side)
        t.left(turn)

poligono(8, 100)

t.pencolor("black")

t.penup()
t.goto(-150, -100)
t.pendown()

poligono(5, 90)

t.penup()
t.goto(-180, -150)
t.pendown()
t.pencolor("red")

for _ in range(5):
    t.forward(120)
    t.right(144) 
t.end_fill

turtle.done()

