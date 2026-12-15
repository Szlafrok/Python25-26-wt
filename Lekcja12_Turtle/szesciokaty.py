import turtle as t

t.bgcolor("#59677d")
t.color("#7dc7ff")
t.pensize(4)
t.hideturtle()

def kwadrat(x: int):
    for i in range(4):
        t.forward(x)
        t.left(90)

def szesciokat(x: int):
    t.fillcolor("#addcff")
    t.begin_fill()
    for i in range(6):
        t.forward(x)
        t.left(60)
    t.end_fill()

szesciokat(150)


