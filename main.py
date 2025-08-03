from operator import truediv
import turtle
import time
import threading
from random import randint
x = randint(-370,370)
y = randint(-270,270)
game_over = False
screen = turtle.Screen()
screen.tracer(0)
screen.title("Catch the turtle")
screen.bgcolor("light blue")
gamer_turtle = turtle.Turtle()
gamer_turtle.penup()
gamer_turtle.shape("turtle")
gamer_turtle.color("dark green")
gamer_turtle.shapesize(2)
gamer_turtle.goto(x,y)
scorer = turtle.Turtle()
scorer.color("dark blue")
scorer.penup()
scorer.hideturtle()
scorer.goto(0, 370)
scorer.clear()
scorer.write(f"Score: 0", align="center", font=("Arial", 24, "bold"))
timer_turtle = turtle.Turtle()
timer_turtle.color("black")
timer_turtle.penup()
timer_turtle.hideturtle()
timer_turtle.goto(0,330)
timer_turtle.write("Timer: ", align="center", font=("Arial", 16, "normal"))
turtle.update()
score = 0
def clickon(x, y):
    global score
    score += 1
    turtle.update()
def countdown(second):
    global game_over
    while second >= 0:
        timer_turtle.clear()
        timer_turtle.write(f"Timer: {second}", align="center", font=("Arial", 16, "normal"))
        time.sleep(1)
        second -= 1
    game_over = True
    timer_turtle.clear()
    timer_turtle.write(f"Gamve Over!", align="center", font=("Arial", 16, "normal"))
def speed_game():
    global game_over
    while game_over == False:
        scorer.clear()
        scorer.write(f"Score: {score}", align="center", font=("Arial", 24, "bold"))
        gamer_turtle.goto(randint(-370, 370), randint(-270, 270))
        turtle.update()
        time.sleep(0.5)
    if game_over == True:
        gamer_turtle.hideturtle()
gamer_turtle.onclick(clickon)
timer_thread = threading.Thread(target=countdown,args=(20,), daemon=True)
game_thread = threading.Thread(target=speed_game)
timer_thread.start()
game_thread.start()
screen.mainloop()
