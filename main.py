from tkinter import *
from datetime import datetime

window = Tk()
window.title("My First GUI Program")
window.geometry("400x300")
lbl = Label(window, text="Hello, There!", fg="blue", bg="yellow", height=1, width=300)

name_lbl = Label(text="Enter Your Full Name:")
name_entry = Entry()

text_box = Text(height=3)

def display():
    name = name_entry.get()
    message = "Welcome to the app! \nToday date is:"
    greet = "Hello " + name + "\n"
    text_box.delete("1.0", END)
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, str(datetime.now().date()))

btn = Button(text="Begin", command=display, height=1, bg="blue", fg="white")
btn.pack()
lbl.pack()
name_lbl.pack()
name_entry.pack()
text_box.pack()
window.mainloop()
