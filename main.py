import turtle as t
import random as rand

direction_list=[0,90,180,270]

t.colormode(255) #zmiana trybu koloru na rgb zamiast przyjmowania string
timmy_the_turtle = t.Turtle()
timmy_the_turtle.shape("turtle")
timmy_the_turtle.width(6)
timmy_the_turtle.speed(1)

def change_color():
    r = rand.randint(0, 255)
    g = rand.randint(0, 255)
    b = rand.randint(0, 255)
    random_color = (r, g, b)
    timmy_the_turtle.color(random_color)

moves=int(input("Please type number of moves: "))
for single_step in range(0, moves):
    timmy_the_turtle.forward(rand.randint(0,101))
    timmy_the_turtle.setheading(rand.choice(direction_list))
    change_color()

screen=t.Screen()
screen.exitonclick()