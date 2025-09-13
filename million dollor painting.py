import turtle as t
import random




tim = t.Turtle()
tim.color('Red')
t.colormode(255)
tim.pensize(10)

screen = t.Screen ()
screen.screensize(400,400)
print(screen.screensize())
tim.speed('fastest')

def rand_color():
        r = random.randint(0,255)
        g = random.randint(0,255)
        b = random.randint(0,255)
        return(r,g,b)

def new_goto_coordinate():
        ref_x = -400
        new_y = tim.ycor() + 15
        return(ref_x,new_y)

tim.up()
tim.goto(-400,-400)

for _ in range (60):
        for __ in range(50):
                tim.pencolor(rand_color())
                tim.down()
                tim.fd(1)
                tim.up()
                tim.fd(15)
        tim.goto(new_goto_coordinate())



screen.exitonclick()