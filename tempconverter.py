from tkinter import *
window = Tk()
window.geometry("700x700")
window.title("Celsius to Fahrenheit Converter")
window.config(bg="lightblue")

def convert():
    c = tempentry.get()
    if c.replace(".", "", 1).isdigit():
        c = float(c)
        f = (c*9/5)+32
        answerlabel.config(text="Temperature in Fahrenheit :"+str(f))

        

titlelabel = Label(window, bg="lightblue", fg="black", font=("Arial", 20, "bold"), text="Celsius -> Fahrenheit")
titlelabel.place(x=200, y=100)

enterlabel = Label(window, bg="lightblue", fg="black", text="Enter temperature in Celsius:")
enterlabel.place(x=50, y=200)

tempentry = Entry(window, fg="black")
tempentry.place(x=250, y=200)
answerlabel = Label(window, bg="lightblue", fg="black", text="")
answerlabel.place(x=250, y=250)

convertbtn = Button(window, fg="black", text="Convert", command=convert)
convertbtn.place(x=250, y=275)

window.mainloop()