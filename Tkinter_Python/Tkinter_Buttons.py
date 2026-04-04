import tkinter as tk

window = tk.Tk()
window.geometry("240x320") # size of window
window.title("Practice PlayGround") # Name of Window

button1 = tk.Button(
    text = "Click me",
    font = ("Times", 15, "bold"),
    foreground = "white",
    background = "black",
    width = 6,
    height = 1,
)
button1.pack()

window.mainloop()