from turtle import Turtle
from random import choice


class Brick(Turtle):

    def __init__(self, x, y):
        super().__init__()

        self.shape("square")
        color = choice(['red', 'green', 'blue'])
        self.color(color)
        self.shapesize(stretch_wid=1, stretch_len=3)
        self.penup()
        self.goto(x, y)