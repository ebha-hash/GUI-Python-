from tkinter import *

window = Tk()
window.title("login")
window.geometry("500x500")

window.config(bg="blue")

ulabel = Label(window, bg="white", fg="black", width="10", text="Username")
ulabel.place(x=100, y=100)
plabel = Label(window, bg="white", fg="black", width="10", text="Password")
plabel.place(x=100, y=150)

uentry = Entry(window, bg="white", fg="black", width="20")
uentry.place(x=200, y=100)
pentry = Entry(window, bg="white", fg="white", width="20")
pentry.place(x=200, y=150)

sbtn = Button(window, bg="white", fg="black",  activebackground="red", activeforeground="white", text="Submit", width="10")
sbtn.place(x=100, y=200)

window.mainloop()