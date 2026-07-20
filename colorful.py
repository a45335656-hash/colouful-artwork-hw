import turtle

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Colour Loop Artwork")

pen = turtle.Turtle()
pen.speed(0)
pen.width(2)

colours = ["red", "orange", "yellow", "green", "blue", "purple", "pink", "cyan"]

def petal(colour):
    pen.fillcolor(colour)
    pen.begin_fill()

    for _ in range(2):
        pen.circle(100, 60)
        pen.left(120)

    pen.end_fill()


for i in range(36):
    petal(colours[i % len(colours)])
    pen.left(10)

pen.hideturtle()
turtle.done()