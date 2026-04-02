from turtle import Turtle, Screen
import random

game_on = False
screen = Screen()
screen.setup(width=500, height=400)
user_bet = screen.textinput(title="Make your bet: ", prompt="Which turtle will win the race? Enter a color: ")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
y_positions = [-70, -40, -10, 20, 50, 80]
all_turtles = []

for turtle_index in range(0, 6):
    new_turtle = Turtle("turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x=-210, y=y_positions[turtle_index])
    all_turtles.append(new_turtle)

if user_bet:
    game_on = True

while game_on:
    for turtle in all_turtles:
        turtle.forward(random.randint(0, 15))
        second_bet = ()
        if turtle.xcor() == 100:
            second_bet = screen.textinput(title="Make another bet: ", prompt="Which turtle will win the race? Enter a color: ")
        if turtle.xcor() > 230:
            turtle_winner = turtle.pencolor()
            game_on = False
            if second_bet == turtle_winner:
                # print(f"You won! The winner was the {turtle_winner} turtle!")
                end_screen = screen.textinput(title=f"You won! The winner was the {turtle_winner} turtle!", prompt="Rate this game from 1-10 ")
            else:
                end_screen = screen.textinput(title=f"You lost. The winner was the {turtle_winner} turtle!", prompt="Rate this game from 1-10 ")


screen.exitonclick()

