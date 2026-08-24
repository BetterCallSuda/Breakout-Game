from turtle import Turtle


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()

        self.score = 0

        self.hideturtle()
        self.color("white")
        self.penup()

        self.goto(350, 310)

        self.update_score()

    def update_score(self):
        self.clear()
        self.write(
            f"Score: {self.score}",
            align="right",
            font=("Arial", 16, "bold")
        )

    def increase_score(self):
        self.score += 1
        self.update_score()