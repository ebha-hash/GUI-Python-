from tkinter import *

window = Tk()
window.title("Traffic Light")
window.geometry("500x500")

stopbtn = Button(window, text="STOP", bg="#FF0000", fg="white", activeforeground="white", activebackground="#0000FF")
stopbtn.pack(side="top")

gobtn = Button(window, text="GO", bg="#008000", fg="white", activeforeground="white", activebackground="#0000FF")
gobtn.pack(side="bottom")

waitbtn = Button(window, text="WAIT", bg="#FFFF00", fg="black", activeforeground="black", activebackground="#0000FF")
waitbtn.pack(side="left")

window.mainloop()