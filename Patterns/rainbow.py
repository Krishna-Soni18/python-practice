import turtle as tur
import colorsys as cs

tur.bgcolor("black")
tur.speed(0)
tur.hideturtle()

num_colors = 50
colors = [cs.hsv_to_rgb(i/num_colors, 1, 1) for i in range(num_colors)]

for i in range(360):
    tur.color(colors[i % num_colors])
    tur.forward(i*3)
    tur.right(121)

tur.done()
