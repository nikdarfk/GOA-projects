from turtle import *

speed(5)
width(7)

color("purple")
begin_fill()
forward(200) 
left(90)
forward(200)
left(90)
forward(200)
left(90)
forward(200)
left(90)
end_fill()
#end of square btw

#next, drawing a door

forward(70)
color("dark red") 
begin_fill()
left(90)
forward(120)
right(90)
forward(60)     #height of the door
right(90)
forward(120)
end_fill()



penup()
goto(200, 200)     #the roof
pendown()
  


color("black") 
begin_fill()
right(150)
forward(200)    
left(120)
forward(200)
end_fill()

penup()
goto(70, 140)
pendown()
color("dark blue")
begin_fill()
right(60)
forward(50)
right(90)
forward(50)
right(90)
forward(50)
right(90)
forward(50)
end_fill()
 
penup()
goto(130, 140)
right(180)
pendown()
color("dark blue")
begin_fill()
forward(50)
right(90)
forward(50)
right(90)
forward(50)
right(90)
forward(50)
right(90)
forward(50)
end_fill()















exitonclick()
