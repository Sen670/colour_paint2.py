from tkinter import *
from tkinter.colorchooser import askcolor
root = Tk()
root.geometry("500x500")
root.configure(bg="grey")

eraser_on = False
line_width = 5
default_colour = "Black"
old_x = None
old_y = None

def use_pen():
    global eraser_on
    eraser_on = False
    #Activates pen button
    set_active_button(pen_button)

def set_active_button(button):
    global active_button
    active_button.config(relief=RAISED)
    button.config(relief=SUNKEN)
    active_button = button

def paint(event):
    global old_x,old_y
    current_colour = "white" if eraser_on else default_colour
    width = change_size.get()

    if old_x and old_y:
        canvas.create_line(old_x,old_y,event.x,event.y,width=width,fill=current_colour,capstyle=ROUND,smooth=TRUE,splinesteps=36)
    
    old_x,old_y = event.x,event.y

def use_eraser():
    global eraser_on
    eraser_on = True
    paint() 


pen_button = Button(root,text="Pen",width=10,command=use_pen)
pen_button.place(x=50,y=25)

eraser_button = Button(root,text="Eraser",width=10,command=use_eraser)
eraser_button.place(x=150,y=25)

colour_button = Button(root,text="Change Colour")
colour_button.place(x=250,y=25)

change_size = Scale(root,from_=1,to=12,orient=HORIZONTAL)
change_size.set(5)
change_size.place(x=350,y=25)

canvas = Canvas(root,bg="White",width=475,height=500)
canvas.place(x=10,y=75)

canvas.bind('<B1-Motion>', paint)
#canvas.bind("<ButtonRelease-1",reset)

active_button = pen_button



root.mainloop()