from turtle import Turtle,Screen
from random import randint
screen=Screen()
mickey=Turtle()
mickey.speed("fastest")
screen.colormode(255)

#lenght-10/10
#dots-20
#space-50

pos=-170
mickey.penup()
mickey.setposition(-30,pos)
for columns in range(10):
    for rows in range(10):
        r = randint(0, 255)
        g = randint(0, 255)
        b = randint(0, 255)
        color = (r, g, b)
        mickey.dot(20,color)
        mickey.penup()
        mickey.forward(50)
        mickey.pendown()
    pos+=50
    mickey.teleport(-30,pos)

screen.exitonclick()
