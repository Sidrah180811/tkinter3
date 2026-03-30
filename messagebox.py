from tkinter import *
from tkinter import messagebox

window = Tk()
window.geometry("200x300")
window.title("Message box")

def msg():
    messagebox.showinfo("Important!", "This software can cause problems")
    messagebox.showwarning("Alert", "Virus found")
    messagebox.showerror("Error!", "There is a problem in the code")
    messagebox.askquestion("Question", "Do you want to restart the game?")
    messagebox.askokcancel("Message", "Do you want to install this program?")
    messagebox.askretrycancel("Error!", "Installation failed")


btn= Button(text="Show message", bg = "Light blue", command= msg)
btn.pack()
window.mainloop()