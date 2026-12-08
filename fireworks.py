import turtle
import random

paper=turtle.Screen()
paper.setup(800,800)
paper.bgcolor("white")

pen=turtle.Turtle()
pen.shape("square")
pen.color("black")
pen.speed("fastest")

pen.penup()
pen.goto(0,0)
pen.pendown()
pen.pensize(5)

def draw_firework():

    for e in range(20):
        pen.forward(100)
        pen.backward(100)
        pen.left(18)

def move():
    x=random.randint(-400,400)
    y=random.randint(-100,400)
    pen.teleport(x,y)

fireworks_count=20
while fireworks_count >0:
    draw_firework()
    move()
    fireworks_count-=1

turtle.done()