from tkinter import *

window = Tk()
window.title("Security Check")
window.geometry("500x500")

enterlabel = Label(window, bg="white", fg="black", text="Enter PIN Code:", width="15")
enterlabel.place(x=100, y=100)
pinentry = Entry(window, bg="white", fg="black", width="20", show="*")
pinentry.place(x=95, y=150)
enterbtn = Button(window, bg="white", fg="black", activebackground="blue", activeforeground="white", text="Enter", width="10")
enterbtn.place(x=100, y=200)

window.mainloop()