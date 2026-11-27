import turtle
turtle0 = turtle.Turtle()
wn = turtle.Screen()
wn.bgcolor("lightgreen")



# Write a function fizz_buzz(n) that prints the numbers from 1 to n, one per line. For
# multiples of 3 print Fizz instead of the number, for multiples of 5 print Buzz, and for
# multiples of both print FizzBuzz. A call to fizz_buzz(16) would produce the following
from operator import index


def fizz_buzz(n):
    for i in range(1,n+1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
            continue
        if i%3 ==0:
            print("fizz")
            continue
        if i%5 ==0:
            print("buzz")
            continue
        print(i)

# fizz_buzz(15)

# 2) Write a function digit_sum(n) that returns the sum of the digits of a non-negative
# whole number n, using only arithmetic (the % and // operators) and no strings. For
# example, digit_sum(1234) returns 10, because 1 + 2 + 3 + 4 = 10, and digit_sum(0)
# returns 0.

def digit_sum(n):
    sum = 0
    for char in str(n):
        if int(char)>=0:
            sum +=int(char)
    return sum

# print(digit_sum(6))

# 3) Write a function alternate_case(s) that returns a new string in which the characters at
# even positions (0, 2, 4, ...) are upper case and the characters at odd positions (1, 3, 5,
# ...) are lower case. Spaces and punctuation take up a position too. For example,
# alternate_case("hello world") returns 'HeLlO WoRlD'.
# (hint: strings are immutable, so build a new string one character at a time.)

def alternate_case(s):
    new_str = ""
    for char in s:
        if s.index(char) %2==0:
            new_str += char.upper()
        else: new_str += char.lower()
    return new_str

# print(alternate_case("bababababa"))

# 4) Write a function draw_polygon(t, sides, length) that makes the turtle t draw a regular
# polygon with the given number of sides. Then use it, inside a loop, to reproduce the
# picture below: a red triangle, a yellow square and a blue pentagon, each with side
# length 60 and drawn with pen size 3. The bottom-left corners of the three shapes are
# at (-150, -30), (-30, -30) and (90, -30). The turtle starts at (0, 0), facing east


def draw_polygon(t,sides,length,color):

    t.pensize(3)

    for i in range(sides):
        t.color(color)

        t.forward(length)
        t.left(360/sides)
        if i == sides-1:
            t.penup()
            t.forward(length)
            t.pendown()
            break


# draw_polygon(turtle1,3,60,"red")
# draw_polygon(turtle1,4,60,"green")
# draw_polygon(turtle1,6,60,"blue")
# draw_polygon(turtle1,8,60,"yellow")


# 5) Write a function filled_square(t, size, color) that draws a filled square with the given
# side length and fill colour, starting from the turtle's current position. Use it in a loop to
# reproduce the picture below: five squares of side 50 in a row, with a gap of 20
# between neighbouring squares. The bottom-left corner of the first square is at
# (-165, -25). The colours alternate: red, blue, red, blue, red

def filled_square(t,size):

        for i in range(5):
            if i%2==0:
                color = "red"
            else: color= "blue"
            t.begin_fill()
            t.fillcolor(color)
            for i in range(4):
                t.forward(size)
                t.left(90)
            t.end_fill()
            t.penup()
            t.forward(size+20)
            t.pendown()



        t.end_fill()

# filled_square(turtle1,50)
# 6) The picture below shows twelve squares of side 80. All of them share one corner at
# the centre of the window, (0, 0), and each square is turned a little more than the one
# before. Write a function draw_square(t, size) and use it in a loop to reproduce the
# picture. Use pen size 2. The turtle starts at (0, 0), facing east.


def draw_square(t,size):
    t.pensize(2)
    for i in range(12):
        for i in range(4):
            t.forward(size)
            t.left(90)
        t.penup()
        t.goto(0,0)
        t.left(30)
        t.pendown()
# draw_square(turtle1,80)

#  Draw a 6 by 6 checkerboard of squares with side length 40, as in the picture below.
# The bottom-left corner of the board is at (-120, -120). The square in the bottom-left
# corner is filled black, and the colours alternate along every row and every column.
# Every square has a black outline. Write a function that draws one square and takes a
# parameter telling it whether to fill the square, and use nested loops to draw the board.

def draw_filled_square2(x,y,t,color,size):
    wn.bgcolor("lightgreen")
    t.fillcolor(color)
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.begin_fill()

    for i in range(4):
        t.forward(size)
        t.left(90)
    t.forward(size)
    t.end_fill()

def draw_checkerboard(t,amount):
    color = True
    for i in range(amount):
        for j in range(amount):
            if color == True:
                draw_filled_square2(40*i,40*j,turtle0,"black",40)
                color = False
            else:
                draw_filled_square2(40*i,40*j,turtle0,"lightgreen",40)
                color = True
        if color == True:
            color = False
        else:
            color = True


draw_checkerboard(turtle0,4)



wn.exitonclick()



