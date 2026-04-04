import tkinter as tk

root = tk.Tk() # Create a Window
root.geometry("500x500") # Size of Window
label = tk.Label(text = "Name") #Label
entry = tk.Entry()
label.pack()
entry.pack()
name = entry.get() #input

root.mainloop()
