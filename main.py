from turtle import Turtle , Screen


tim = Turtle()
screen = Screen()
def forw():
    tim.forward(10)
def back():
    tim.bk(10)
def up():
    new_heading = tim.heading() + 10
    tim.setheading(new_heading)
       
def down():
    new_heading = tim.heading() - 10
    tim.setheading(new_heading)
def clear():
    tim.reset()


screen.listen()
screen.onkey(key="s",fun=back)
screen.onkey(key="w",fun=forw)
screen.onkey(key="a",fun=up)
screen.onkey(key="d",fun=down)
screen.onkey(key="c",fun=clear)
screen.exitonclick()