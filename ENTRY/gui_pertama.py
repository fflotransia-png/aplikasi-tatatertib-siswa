import tkinter as tk

# buat window
root = tk.Tk()
root.title("Welcome")
root.geometry("300x150")

# teks
label = tk.Label(root, 
                 text="Hello, Everybodyyy",
                 font=("Arial", 16),
                 bg="pink",
                 fg="maroon",
                 height=2,
                 width=30,
                 relief="flat")

label.pack(pady=20)

# button
def klik():
    label.config(text="Semangat yaa jalani harinyaaa")

button = tk.Button(root, text="Klik Aku", command=klik)
button.pack()

# jalankan GUI
root.mainloop() 