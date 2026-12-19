from tkinter import *
window = Tk()
window.geometry("700x700")
window.title("Currency Converter: USD to INR")
window.config(bg="lightpink")

def convert():
    m = moneyentry.get()
    if m.replace(".", "", 1).isdigit():
        m = float(m)
        f = (m*6)
        resulttxt.delete("1.0", END)
        resulttxt.insert(END, str(f)+" Rupees")

        

titlelabel = Label(window, bg="lightpink", fg="black", font=("Arial", 20, "bold"), text="USD → INR")
titlelabel.place(x=200, y=100)

enterlbl = Label(window, bg="lightpink", fg="black", text="Enter USD ($) :")
enterlbl.place(x=100, y=200)

moneyentry = Entry(window, fg="black")
moneyentry.place(x=250, y=200)

resultlbl = Label(window, bg="lightpink", fg="black", text="Result in INR: ")
resultlbl.place(x=100, y=325)

resulttxt = Text(window, fg="black", height=1, width=20)
resulttxt.place(x=250, y=325)

convertbtn = Button(window, fg="black",bg="lightgreen", text="Convert", command=convert)
convertbtn.place(x=250, y=260)

window.mainloop()