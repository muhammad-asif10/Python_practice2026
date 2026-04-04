import tkinter as tk

window = tk.Tk()
window.geometry("240x320") # size of window
window.title("Practice PlayGround") # Name of Window

greeting = tk.Label(
    text = "Hello, Tkinter!",
    font = ("Times", 20, "bold"), # Font style
    foreground = "white",
    background = "black",
    width = 15,
    height = 30,
)

greeting.pack()

window.mainloop()