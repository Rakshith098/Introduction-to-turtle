import turtle

turtle.Screen().bgcolor("Brown")

turtle.Screen().setup(400, 300)

turtle.title("Welcome to Rakshith's Turtle Screen")
board = turtle.Turtle()
for i in range(4):
    board.forward(100)
    board.left(90)
    i = i+1

turtle.done()