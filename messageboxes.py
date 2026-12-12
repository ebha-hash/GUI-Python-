from tkinter import *
from tkinter import messagebox

window = Tk()
window.geometry("700x700")
window.title("Messagebox")

label1 = Label(window, bg="white", fg="black", text="Different Messageboxes")
label1.place(x=100, y=100)

messagebox.showinfo("Info", "This is a Messagebox")
messagebox.showwarning("Warning", "Warning")
messagebox.showerror("Error", "Type123 Error")
messagebox.askquestion("Question", "Do you want to continue?")
messagebox.askokcancel("Ask", "Do you want to cancel?")
messagebox.askyesno("Question", "Are you sad?")
messagebox.askretrycancel("Retry", "Try Again?")

window.mainloop()