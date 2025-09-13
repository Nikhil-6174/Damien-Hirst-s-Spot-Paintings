import turtle as t
import random
import colorgram

# Color extraction from an image
# https://www.bing.com/ck/a?!&&p=149c59c5594eddbe08fee7c1a6dc691c4769d4aa67f7bf20cecf205f1be42e14JmltdHM9MTc1NzYzNTIwMA&ptn=3&ver=2&hsh=4&fclid=3a9ec379-49bc-6e81-10a8-d6f648116f3a&psq=colorgram+python&u=a1aHR0cHM6Ly9weXBpLm9yZy9wcm9qZWN0L2NvbG9yZ3JhbS5weS8

colors = colorgram.extract(r"path to png image",999999999999999999999999)

color_list = []

for color in colors:
        red_c = color.rgb.r
        blue_c = color.rgb.b
        green_c = color.rgb.g
        color_list.append((red_c,green_c,blue_c))

#print(color_list)

# Using the extracted colors to draw

tim = t.Turtle()
tim.color('Red')
tim.ht()
t.colormode(255)
tim.pensize(10)

screen = t.Screen ()
screen.screensize(400,400)
print(screen.screensize())
tim.speed('fastest')

def new_goto_coordinate():
        ref_x = -400
        new_y = tim.ycor() + 25
        return(ref_x,new_y)

tim.up()
tim.goto(-400,-400)

for _ in range (30):
        for __ in range(33):
                tim.down()
                tim.dot(20,random.choice(color_list))
                tim.up()
                tim.fd(25)
        tim.goto(new_goto_coordinate())

screen.exitonclick()