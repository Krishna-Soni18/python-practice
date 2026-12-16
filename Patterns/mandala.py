import turtle

t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")
t.pensize(2)

colors = ["red", "orange", "yellow", "cyan","magenta"]

for i in range(36):
    t.color(colors[i % 5])
    for j in range(6):
        t.circle(80)
        t.left(60)
    t.left(10)

t.hideturtle()
turtle.done()
