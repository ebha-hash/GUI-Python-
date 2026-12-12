from tkinter import *

window = Tk()
window.title("Music Player")
window.geometry("500x500")

label = Label(window, fg="black", text="Now Playing", font=("Helvetica", 20))
label.place(x=125, y=50)

l1 = Listbox(window, height=10, width=25, bg="white", activestyle="underline", highlightcolor="blue", font=("Helvetica", 15))
l1.insert(1, "Song 1: Intro")
l1.insert(2, "Song 2: Cool Beats")
l1.insert(3, "Song 3: Python Rap")
l1.insert(4, "Song 4: Coding LoFi")
l1.insert(5, "Song 5: Outro")
l1.place(x=125, y=100)

play = Button(window, bg="lightgreen", fg="black", font=("Helvetica"), text="Play", activebackground="blue", activeforeground="white")
play.place(x=50, y=400)
pause = Button(window, bg="orange", fg="black", font=("Helvetica"), text="Pause", activebackground="blue", activeforeground="white")
pause.place(x=150, y=400)
next = Button(window, bg="lightblue", fg="black", font=("Helvetica"), text="Next", activebackground="blue", activeforeground="white")
next.place(x=425, y=400)

window.mainloop()