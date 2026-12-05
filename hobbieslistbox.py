from tkinter import *

window = Tk()
window.title("My Hobbies")
window.geometry("500x500")

label = Label(window, bg="white", fg="black", text="Things I like to do", width=25)
label.place(x=200, y=100)
l1 = Listbox(window, height=10, width=20, bg="white", activestyle="dotbox", fg="black")
l1.insert(1,"Badminton")
l1.insert(2, "Reading")
l1.insert(3, "Computing")
l1.insert(4, "Drawing")
l1.insert(5, "Basketball")
l1.place(x=220, y=150)

window.mainloop()