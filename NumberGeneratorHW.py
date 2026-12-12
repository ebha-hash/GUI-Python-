from tkinter import *

window = Tk()
window.geometry=("500x500")
window.title("Number Generator")
bg_colour="lightblue"
window.config(bg=bg_colour)

l1 = Listbox(window, height=20, bg=bg_colour, borderwidth=0, highlightthickness=0)
l1.place(x=50, y=30)

for i in range(1, 101):
    l1.insert(END, f"Number {i}")

window.mainloop()