from tkinter import *

window = Tk()
window.title("Newsletter")
window.geometry("400x200")
window.config(bg="lightblue")

tlabel = Label(window, bg="lightblue", fg="black", text="Subscribe to our Newsletter", font=("Arial", 15, "bold"))
tlabel.place(x=80, y=20)
elabel = Label(window, fg="black", text="Email:")
elabel.place(x=50, y=80)
entry = Entry(window, bg="white", fg="black", font=("Helvetica"), width=20)
entry.place(x=100, y=80) 
button = Button(window, bg="white", fg="black", text="Subscribe")
button.place(x=150, y=130)

window.mainloop()