import tkinter as tk
import turtle as t

###Python Turtle Graphing Calculator created by Ben Schoohoven

#This fuction asks the user for the Y scale and X scale of the graph
#The values are used to change the sized of graphed functions
def ask_window():
    print("MAX WINDOW IS 100!")
    print("The bigger the window,The slower and less accurate the graphing will be.")
    while True: 
        try:
            x_window = float(input("\nWhat is the x window?: "))
            y_window = float(input("What is the y window?: "))
            x_scl=float(input("What is the x scale?: "))
            y_scl= float(input("What is the y scale?: "))
        except:
            print("\nTHAT IS NOT A NUMBER!! TRY AGAIN!\n")
            continue
        
        if x_window<5 or y_window<5:
            print("\nWindow must be greater than 5, try again.")
            continue
        
        if x_scl<1 or y_scl<1:
            print("\nScale must be greater than 1, try again.")
            continue
        
        if x_scl > x_window or y_scl > y_window:
            print("\nScale must be less than the window, try again.")
            continue
        
        if x_window >100 and y_window >100:
            print("Max window is 100, try again.")
            continue
        
        print("\nA new window has opened, try typing a function in the inputs!")
        print("Or type 'change window' to chance the window size.")
        return [x_window, y_window, x_scl, y_scl]
        
x_scl, y_scl, xs, ys = ask_window()

#The next 7 paragraphs creates the tkinter widgits and
#formats them in a window.
root = tk.Tk()
root.geometry('660x480')
root.configure(bg="grey")
root.title("Python Graphing Calculator")
window_y=60

#Each of the Stringvar() Paragraphs create the input boxes
sv = tk.StringVar()
sv.trace("w", lambda name, index, mode, sv=sv: input_changed(sv,sj,sk,sf,sl,sp))
e = tk.Entry(root, textvariable=sv, bg="red", cursor= "arrow", bd=3)
e.place(x=7,y=window_y)


sj = tk.StringVar()
sj.trace("w", lambda name, index, mode, sj=sj: input_changed(sv,sj,sk,sf,sl,sp))
ef = tk.Entry(root, textvariable=sj, bg="light blue", cursor = "dot", bd=3)
ef.place(x=7,y=window_y+30)

sk = tk.StringVar()
sk.trace("w", lambda name, index, mode, sk=sk: input_changed(sv,sj,sk,sf,sl,sp))
eff = tk.Entry(root, textvariable=sk, bg="light green", cursor = "cross", bd=3)
eff.place(x=7,y=window_y+60)


sf = tk.StringVar()
sf.trace("w", lambda name, index, mode, sf=sf: input_changed(sv,sj,sk,sf,sl,sp))
efff = tk.Entry(root, textvariable=sf, bg="yellow", cursor="exchange", bd=3)
efff.place(x=7,y=window_y+90)


sl = tk.StringVar()
sl.trace("w", lambda name, index, mode, sl=sl: input_changed(sv,sj,sk,sf,sl,sp))
effff = tk.Entry(root, textvariable=sl, bg="orange", cursor="heart", bd=3)
effff.place(x=7,y=window_y+120)


sp = tk.StringVar()
sp.trace("w", lambda name, index, mode, sp=sp: input_changed(sv,sj,sk,sf,sl,sp))
efffff = tk.Entry(root, textvariable=sp, bg="brown", cursor="dotbox", bd=3)
efffff.place(x=7,y=window_y+150)

#This inserts the credits into the tkinter window
text = tk.Label(root,text="Software Engineered by:\nBen Schoo", bg="black", padx=5,pady=1, fg="white")
text.place(x=8,y=10)

canvas= tk.Canvas(root)
canvas.config(width=450,height=450)
canvas.place(x=202,y=18)
screen=t.TurtleScreen(canvas)
screen.bgcolor("black")
t=t.RawTurtle(screen, shape="turtle")


#draws the X and Y axis' using the asked for values
def draw_window():
    global x_scl,y_scl,xs,ys
    screen.tracer(0,0)
    t.ht()
    t.clear()
    t.pensize(4)
    t.color("white")
    t.setheading(0)
    for i in range(2):
        t.setposition(0,0)
        t.left(180)
        for j in range(int(x_scl/xs)+1):
            t.pendown()
            t.forward(200*(xs/x_scl))
            t.left(90)
            t.forward(5)
            t.backward(10)
            t.forward(5)
            t.right(90)
    t.left(90)
    for i in range(2):
        t.setposition(0,0)
        t.left(180)
        for j in range(int(y_scl/ys)+1):
            t.pendown()
            t.forward(200*(ys/y_scl))
            t.left(90)
            t.forward(5)
            t.backward(10)
            t.forward(5)
            t.right(90)
    t.penup()
    #t.update()
    t.pensize(3)

#solves the inputed function at every single X coordinate 
#sends the turtle to the answer position to draw the function.
def eval_draw(inputs):
    global x_scl, y_scl, x, y, l
    try:
        while True:
            y = eval(inputs,{"x":x, "X":x})
            try:
                if abs(l-y)>100:
                    t.penup()
                    x+=0.01
            except:
                pass
            x += 0.01
            t.setposition(float(x/(x_scl/200)),float(y/(y_scl/200)))
            if t.pos()[0]<-350:
                x+=0.5*(x_scl)
                continue
            t.pendown()
            if t.pos()[0]>=250:
                break
            l=y
            
        t.penup()
    except:
        pass

#Checks for the change window input
#Also checks if the inputed text can even be evaluated before
#continuing with the code. helps speed up program.
def text_check(text):
    global x, x_scl, y_scl, xs, ys
    if text.get() !="":
        if text.get().lower()=="change window":
            x_scl, y_scl, xs, ys = ask_window()
            text.set('')
        try:
            inputs=text.get()
            j=eval(inputs,{"x":x,"X":x})
        except:
            return True

#makes the function customizable and gets the proper input to draw.
def draw_function(text,color):
    global x
    inputs=text.get()
    x=-110
    try:
        t.color(color)
        eval_draw(inputs)
    except:
        pass

#This is the main function where all the functions are put together
#This function is called every single time the input in one of the fields changes
def input_changed(sv,sj,sk,sf,sl,sp):
    global x, x_scl, y_scl, xs, ys, y
    x=-100
    if text_check(sj) or text_check(sv) or text_check(sf) or text_check(sk) or text_check(sl) or text_check(sp):
        return
  
    draw_window()
    
    draw_function(sv,"red")
    
    draw_function(sj,"light blue")
    
    draw_function(sk,"light green")

    draw_function(sf,"yellow")
    
    draw_function(sl,"orange")
    
    draw_function(sp,"brown")
    
root.mainloop()