from turtle import *
import time


#settings for the screen
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 700
BACKGROUND = "black"
TITLE = "Breakout"


screen = Screen()
screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
screen.bgcolor(BACKGROUND)
screen.title(TITLE)

screen.tracer(0)

game_is_on = True

while game_is_on:


    screen.update()




screen.exitonclick()







