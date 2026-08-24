from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from brick import Brick
from scoreboard import Scoreboard
import time



# -----------------------------
# Screen Settings
# -----------------------------

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 700
BACKGROUND = "black"
TITLE = "Breakout"


# -----------------------------
# Create Screen
# -----------------------------

screen = Screen()

screen.setup(
    width=SCREEN_WIDTH,
    height=SCREEN_HEIGHT
)

screen.bgcolor(BACKGROUND)
screen.title(TITLE)

screen.tracer(0)



#-----------------------------
#Bricks  Settings
#----------------------------

bricks = []

for row in range(5):
    for column in range(10):

        x = -400 + column * 85
        y = 250 - row * 35

        brick = Brick(x, y)
        bricks.append(brick)




# -----------------------------
# Game Loop
# -----------------------------

scoreboard = Scoreboard()
game_is_on = True

#paddle
paddle = Paddle()

screen.listen()

screen.onkey(paddle.move_left, "Left")
screen.onkey(paddle.move_right, "Right")

#ball settings
ball = Ball()

#paddle setttings
left_pressed = False
right_pressed = False

def left_press():
    global left_pressed
    left_pressed = True


def left_release():
    global left_pressed
    left_pressed = False


def right_press():
    global right_pressed
    right_pressed = True


def right_release():
    global right_pressed
    right_pressed = False


#------

# -----------------------------
# Keyboard Bindings
# -----------------------------

screen.listen()

screen.onkeypress(left_press, "Left")
screen.onkeyrelease(left_release, "Left")

screen.onkeypress(left_press, "a")
screen.onkeyrelease(left_release, "a")

screen.onkeypress(right_press, "Right")
screen.onkeyrelease(right_release, "Right")

screen.onkeypress(right_press, "d")
screen.onkeyrelease(right_release, "d")


#----------
# Restart Function
#----------


def exit_game():
    global game_is_on
    game_is_on = False
    screen.bye()

screen.listen()

screen.onkey(exit_game, "Escape")

while game_is_on:
    if left_pressed:
        paddle.move_left()

    if right_pressed:
        paddle.move_right()


    #update ball movement
    ball.move()

    #left and right wall bounce back
    if ball.xcor() > 430 or ball.xcor() < -430:
        ball.bounce_x()

    # Top wall
    if ball.ycor() > 330:
        ball.bounce_y()


    #ball bounces when paddle collision

    if (
            ball.ycor() < -270
            and ball.ycor() > -300
            and paddle.xcor() - 70 < ball.xcor() < paddle.xcor() + 70
            and ball.y_move < 0
    ):
        ball.bounce_y()

    # Brick collision
    for brick in bricks:

        if ball.distance(brick) < 35:

            brick.hideturtle()
            bricks.remove(brick)

            scoreboard.increase_score()

            ball.bounce_y()

            if len(bricks) == 0:
                game_is_on = False

            break

    # Ball missed the paddle
    if ball.ycor() < -330:
        game_is_on = False

    screen.update()

    time.sleep(0.01)




if len(bricks) == 0:
    message = Turtle()
    message.hideturtle()
    message.color("white")
    message.write(
        "YOU WIN!",
        align="center",
        font=("Arial", 30, "bold")
    )
else:
    message = Turtle()
    message.hideturtle()
    message.color("white")
    message.write(
        "GAME OVER",
        align="center",
        font=("Arial", 30, "bold")
    )



screen.exitonclick()




