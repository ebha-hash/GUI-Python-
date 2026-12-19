from tkinter import *
import calendar

def showcalendar():
    window2 = Tk()
    window2.geometry("200x200")
    window2.title("CALENDAR")

    year = int(entry.get())
    c = calendar.calendar(year)
    calendarlbl = Label(window2, text=c)
    calendarlbl.grid(row = 3, column = 1)

    window2.mainloop()

if __name__ == "__main__":
    window = Tk()
    window.geometry("200x200")
    window.title("CALENDAR")    

    titlelbl = Label(window, fg="black", bg="grey",font=("Arial", 12, "bold") ,text="CALENDAR")
    titlelbl.place(x=50 ,y=20)
    enterlbl = Label(window, fg="black", bg="lightgreen", text="Enter Year: ")
    enterlbl.place(x=60, y=50)
    entry = Entry(window, fg="black", width=20)
    entry.place(x=30, y=75)
    showbtn = Button(window, fg="black", bg="lightgreen", text="Show Calendar", command=showcalendar)
    showbtn.place(x=45, y=100)
    exitbtn = Button(window, fg="black", text="Exit", command=exit)
    exitbtn.place(x=75, y=130)    

    window.mainloop()