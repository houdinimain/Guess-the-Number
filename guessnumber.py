from tkinter import *

window = Tk()
window.title("Meal Order app")
window.geometry("900x900")
window.config(background ="blue")

heading = Label(window,text ="Guess The Number",bg = "white",font = ("arial",35))
heading.place(x = 290,y = 50)

name = Label(window,text = "Enter your name", bg = "white",font = ("arial",18))
name.place(x = 100,y = 150)
name_entry = Entry(window,width = 40)
name_entry.place(x = 290, y = 150 )


confirm_button = Button(window,text = "submit",command = window)
confirm_button.place(x = 350, y = 220 )





name = Label(window,text = "Enter the number", bg = "white",font = ("arial",18))
name.place(x = 100,y = 320)
name_entry = Entry(window,width = 40)
name_entry.place(x = 300, y = 320 )


confirm1_button = Button(window,text = "submit",command = window)
confirm1_button.place(x = 350, y = 370 )




















window.mainloop()





























window.mainloop()