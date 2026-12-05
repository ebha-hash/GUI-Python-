from tkinter import *

window = Tk()
window.title("Homework")
window.geometry("500x500")

btn1 = Button(window, bg="red", fg="white",activebackground="blue", activeforeground="white",text="Top", width=5)
btn1.pack(side="top")
btn2 = Button(window, bg="green", fg="white",activebackground="blue", activeforeground="white", text="Right",width=5)
btn2.pack(side="right")
btn3 = Button(window, bg="yellow", fg="black", activebackground="blue", activeforeground="white", text="Bottom",width=5)
btn3.pack(side="bottom")
btn4 = Button(window, bg="orange", fg="white", activebackground="blue", activeforeground="white", text="left",width=5)
btn4.pack(side="left")

window.mainloop()