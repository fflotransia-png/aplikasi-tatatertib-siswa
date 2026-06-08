import tkinter as tk

def tampilkan(event):
    print

root = tk.Tk()

label = tk.Label(root, text="klik area ini", width=10, height=10, bg="lightgrey")
label.pack()

label.bind("<Button-1>", klik_mouse)


root.mainloop()