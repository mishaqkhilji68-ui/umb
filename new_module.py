from tkinter import*
from datetime import date
application=Tk()
application.title("codingal INTERFACE")
application.geometry('600x800')
lb1=Label(text="Hey There!",fg="black",bg="blue",height=1,width=10)
lb2=Label(text="Enter your full name",fg="black",bg="red",height=1,width=10)
ent=Entry()
def display():
    name=ent.get()
    global message
    message="welcome to application today date is:"
    greet="hello"+name
    textbox.insert(END,greet)
    textbox.insert(END,message)
    textbox.insert(END,date.today())
textbox=Text(height=7)
button=Button(text="begin",fg="black",bg="red",command=display,height=1)
lb1.pack()
lb2.pack()
ent.pack()
button.pack()
textbox.pack()
application.mainloop()