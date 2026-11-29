from turtle import *
import time

t = Turtle()
t2 = Turtle()
t3 = Turtle()
t4 = Turtle()
t5 = Turtle()
t6 = Turtle()
t7 = Turtle()
t8 = Turtle()
t9 = Turtle()


screen = Screen()
#screen.tracer(0)


#1st trapezium

coords = (-100,50),(100,50), (50,0), (-50,0)
register_shape("p",coords)

def tra1():
    tracer(0)
    t.penup()
    t.goto(0,200)
    t.pendown()
    t.shape("p")
    t.setheading(90)
    update()


#2nd trapezium
def tra2():    
    tracer(0)
    t2.penup()
    t2.goto(50,150)
    t2.pendown()
    
    t2.shape("p")
    t2.setheading(360)
    update()

#3rd trapezium
def tra3():
    tracer(0)
    t3.penup()
    t3.goto(0,100)
    t3.pendown()
    t3.shape("p")
    t3.setheading(270)
    update()

#4rth trapezium
def tra4():
    tracer(0)
    t4.penup()
    t4.goto(-50,150)
    t4.pendown()
    
    t4.shape("p")
    t4.setheading(180)
    update()

#down patterns
def tra5():
    tracer(0)
    t5.penup()
    t5.goto(0,0) #originally was 0,0
    t5.pendown()
   
    t5.shape("p")
    t5.setheading(90)
    update()


#2nd trapezium
def tra6():
    tracer(0)
    t6.penup()
    t6.goto(50,-50)
    t6.pendown()
 
    t6.shape("p")
    t6.setheading(360)
    update()

#3rd trapezium
def tra7():
    tracer(0)
    t7.penup()
    t7.goto(0,-100)
    t7.pendown()
    t7.shape("p")
    t7.setheading(270)
    update()

#4rth trapezium
def tra8():
    tracer(0)
    t8.penup()
    t8.goto(-50,-50)
    t8.pendown()
    t8.shape("p")
    t8.setheading(180)
    update()

#defining funs for num

#0
def zero():
    for y in(t3,t5):
        y.hideturtle()
    for y in(t,t2,t4,t6,t7,t8):
        y.showturtle()
    for s in (tra1,tra2,tra4,tra6,tra7,tra8):
        s()

#1
def one():
    
    for y in(t,t3,t4,t5,t7,t8):
        y.hideturtle()
    for i in(t2,t6):
        i.showturtle()
    for s in (tra2,tra6):
        s()
        
#2
def two():
    
    t4.hideturtle()
    t5.hideturtle()
    t6.hideturtle()
    for i in(t,t2,t3,t7,t8):
        i.showturtle()
    for s in (tra1,tra2,tra3,tra8,tra7):
        s()
    
#3
def three():
    
    t4.hideturtle()
    t8.hideturtle()
    for i in(t,t2,t3,t5,t6,t7):
        i.showturtle()
    for s in (tra1,tra2,tra3,tra5,tra6,tra7):
        s()

#4
def four():

    t.hideturtle()
    t7.hideturtle()
    t8.hideturtle()
    for i in(t2,t3,t4,t5,t6):
        i.showturtle()
    for s in (tra2,tra3,tra4,tra5,tra6):
        s()    

#5
def five():
    
    t2.hideturtle()
    t8.hideturtle()
    for i in(t,t3,t4,t5,t6,t7):
        i.showturtle()
    for s in (tra1,tra3,tra4,tra5,tra6,tra7):
        s()       
#6
def six():
    
    t2.hideturtle()
    for i in(t,t3,t4,t5,t6,t7,t8):
        i.showturtle()
    for s in (tra1,tra3,tra4,tra5,tra6,tra7,tra8):
        s()  
#7
def seven():

    for y in(t3,t4,t5,t7,t8):
        y.hideturtle()
    for i in(t,t2,t6):
        i.showturtle()
    for s in (tra1,tra2,tra6):
        s()

#8
def eight():
 
    for i in(t,t2,t3,t4,t5,t6,t7,t8):
        i.showturtle()
    for s in (tra1,tra3,tra4,tra5,tra6,tra7,tra8):
        s()  
#9
def nine():
   
    t8.hideturtle()
    for i in(t,t2,t3,t4,t5,t6,t7):
        i.showturtle()
    for s in (tra1,tra2,tra3,tra4,tra5,tra6,tra7):
        s()  

"""for i in (zero(),one(),two(),three(), four(), five(), six(), seven(), eight(), nine()):
    i
    time.sleep(1)"""

for i in range(1):
    zero()
    time.sleep(1)
    one()
    time.sleep(1)
    two()
    time.sleep(1)
    three()
    time.sleep(1)
    four()
    time.sleep(1)
    five()
    time.sleep(1)
    six()
    time.sleep(1)
    seven()
    time.sleep(1)
    eight()
    time.sleep(1)
    nine()
    time.sleep(1)



screen.mainloop()