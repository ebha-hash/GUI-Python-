from tkinter import *
window = Tk()
window.geometry("500x500")
window.title("Area Calculator")

def calculate():
    l = lengthentry.get()
    w = widthentry.get()
    if l.replace(".", "", 1).isdigit() and w.replace(".", "", 1).isdigit():
        l = float(l)
        w = float(w)
        f = (l*w)
        resultlbl.config(text="Area: "+str(f) +" sq units")

lengthlbl = Label(window, fg="black", text="Length:", font=("Arial", 12))
lengthlbl.place(x=50, y=50)
lengthentry = Entry(window, fg="black")
lengthentry.place(x=125, y=50)
widthlbl = Label(window, fg="black", text="Width:", font=("Arial", 12))
widthlbl.place(x=50, y=100)
widthentry = Entry(window, fg="black")
widthentry.place(x=125, y=100)

calcbtn = Button(window, fg="black", bg="lightgreen", text="Calculate Area", command=calculate)
calcbtn.place(x=100, y=150)

resultlbl = Label(window, fg="black")
resultlbl.place(x=75, y=200)

window.mainloop()