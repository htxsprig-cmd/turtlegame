import random
import turtle

WIDTH = 900
HEIGHT = 700

screen = turtle.Screen()
screen.setup(WIDTH, HEIGHT)
screen.title("Leaf Eater")
screen.bgcolor("#2e7d32")
screen.tracer(0)

score = 0

player = turtle.Turtle()
player.shape("turtle")
player.color("#1b5e20")
player.shapesize(1.2)
player.penup()
player.speed(0)

leaf = turtle.Turtle()
leaf.shape("circle")
leaf.color("#7cb342")
leaf.shapesize(0.7)
leaf.penup()
leaf.speed(0)

score_board = turtle.Turtle()
score_board.hideturtle()
score_board.penup()
score_board.color("white")
score_board.goto(0, HEIGHT // 2 - 40)

instructions = turtle.Turtle()
instructions.hideturtle()
instructions.penup()
instructions.color("white")
instructions.goto(0, HEIGHT // 2 - 80)


def spawn_leaf():
    while True:
        x = random.randint(-WIDTH // 2 + 40, WIDTH // 2 - 40)
        y = random.randint(-HEIGHT // 2 + 40, HEIGHT // 2 - 40)
        if player.distance(x, y) > 140:
            leaf.goto(x, y)
            break


def update_scoreboard():
    score_board.clear()
    score_board.write(f"Leaves eaten: {score}", align="center", font=("Arial", 20, "bold"))


def turn_up():
    player.setheading(90)


def turn_down():
    player.setheading(270)


def turn_left():
    player.setheading(180)


def turn_right():
    player.setheading(0)


def update_game():
    global score

    player.forward(4 + score * 0.1)

    if player.xcor() > WIDTH // 2 - 20:
        player.setx(WIDTH // 2 - 20)
        player.setheading(180 - player.heading())
    elif player.xcor() < -WIDTH // 2 + 20:
        player.setx(-WIDTH // 2 + 20)
        player.setheading(180 - player.heading())

    if player.ycor() > HEIGHT // 2 - 20:
        player.sety(HEIGHT // 2 - 20)
        player.setheading(-player.heading())
    elif player.ycor() < -HEIGHT // 2 + 20:
        player.sety(-HEIGHT // 2 + 20)
        player.setheading(-player.heading())

    if player.distance(leaf) < 26 + score * 2:
        score += 1
        player.shapesize(1.2 + score * 0.08)
        spawn_leaf()

    update_scoreboard()
    screen.update()
    screen.ontimer(update_game, 16)


spawn_leaf()
update_scoreboard()
instructions.write("Use arrow keys to chase leaves", align="center", font=("Arial", 16, "bold"))

screen.listen()
screen.onkeypress(turn_up, "Up")
screen.onkeypress(turn_down, "Down")
screen.onkeypress(turn_left, "Left")
screen.onkeypress(turn_right, "Right")

update_game()

turtle.done()
