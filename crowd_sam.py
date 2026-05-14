# sam xu
# blk 3

import math
import random
import turtle

turtle.setup(width=4000, height=2000, startx=0, starty=0)
t = turtle.Turtle()
# t.shape('turtle')

# t.speed(0)
# t.speed(1)
turtle.tracer(0, 0)
t.pensize(1)

def autoPenUD(dx, dy, ud):
    t.penup()
    t.goto(t.xcor()+dx, t.ycor()+dy)
    if ud == 'd':
        t.pendown()

def polygon(n, size):
    if n < 3:
        print('n must be greater than 3\n')
        return
    elif size == 0:
        print('size must be greater than 0\n')
        return
    else:
        turning_angle = 360/n
        t.pendown()
        for i in range(n):
            t.forward(size)
            t.left(turning_angle)
    t.penup()

def jump_to(x, y):
    t.goto(x, y)
    t.pendown()

def jump_to_test():
    for x in [0, 100]:
        for y in [0, 100]:
            jump_to(x, y)
            polygon(5, 50)


def circle(r):
    n = 100
    size = 2 * r * math.sin (math.pi / n)
    polygon(n, size)

def circle_test():
    t.goto (-500, 0)
    for i in range(1, 11):
        circle(100 - i*10)
        t.penup()
        t.goto(-500, 0+i*10)        


def eye(r):
    t.pendown()
    for i in range(2):
        r -= i*(r/2)
        n = 100
        size = 2 * r * math.sin (math.pi / n)
        if i == 0:
            polygon(n, size)
        else:
            t.begin_fill()
            polygon(n, size)
            t.end_fill()
    t.penup()
# eye(25)

def eye_test():
    for i in range(2):
        eye(50)
        t.goto(t.xcor()+125, t.ycor())

def eyes4Head (size):
    global x #reuse later in head?
    t.penup()
    x = size*2.5
    t.goto(t.xcor()-x/2, t.ycor())
    for i in range(2):
        eye(size)
        if i == 0:
            t.goto(t.xcor()+x, t.ycor())

def nose(size):
    t.pendown()
    for i in range(1,3):
        t.right(i*58)
        t.forward((3/i)*size)
    t.seth(0)
    t.penup()
    # t.right(60)
    # t.forward(3*size/2)
    # t.right(120)
    # t.forward(size)

def mouth(size, style):
    t.pendown()
    if style == 'happy':
        t.seth(-90)
        t.circle(size, 180)
    elif style == 'sad':
        t.seth(90)
        autoPenUD(2*size, -size, 'd')
        t.circle(size, 180)
    elif style == 'surprised':
        t.circle(size)
    t.penup()

def head(size, style):
    t.penup()
    t.goto(t.xcor(), t.ycor()+size)
    eyes4Head(size)
    autoPenUD(-x/2, -size*2/3, 'u')
    nose(size)
    autoPenUD(-size/2, -size*2/3, 'u')
    mouth(size, style)
    autoPenUD(size/2, size*4, 'd')

head(10, 'sad')


# t.pendown()
  
# # t.seth(-90)
# # t.circle(50, 180)

# t.seth(90)
# t.circle(50, 180)

# t.circle(50)
# t.penup()


turtle.update()
turtle.done()