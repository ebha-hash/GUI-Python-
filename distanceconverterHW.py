from tkinter import *
window = Tk()
window.geometry("700x700")
window.title("Distance Converter")
window.config(bg="lightpink")

def convert():
    m = distentry.get()
    if m.replace(".", "", 1).isdigit():
        m = float(m)
        f = (m*6)
        resultlbl.config(text="Distance in Kilometers :"+str(f))

        
titlelabel = Label(window, bg="lightpink", fg="black", font=("Arial", 20, "bold"), text="Miles → Kilometers")
titlelabel.place(x=225, y=125)

enterlabel = Label(window, bg="lightpink", fg="black", text="Enter Miles:", font=("Arial", 12, "bold"))
enterlabel.place(x=200, y=200)

distentry = Entry(window, fg="black")
distentry.place(x=350, y=200)
resultlbl = Label(window, bg="lightpink", fg="black", text="")
resultlbl.place(x=175, y=250)

convertbtn = Button(window, fg="black", text="Convert", command=convert)
convertbtn.place(x=300, y=250)

window.mainloop()