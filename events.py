from tkinter import *

window = Tk()
window.title("Events")
window.geometry("200x100")

def event_function(event):
    print(event.char)

window.bind("<Key>", event_function)
def event_function2(event):
    print(event.keysym)

window.bind("<Up>", event_function2)
window.mainloop()