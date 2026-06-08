import tkinter as tk

root = tk.Tk()
root.title("sheilaon7")
root.geometry("400x300")

# Buat Canvas
canvas = tk.Canvas(root, width=400, height=300, bg="white")
canvas.pack()

#garis
canvas.create_line(50, 50, 300, 50, fill="yellow", width=2)

#oval
canvas.create_oval(50, 100, 150, 180, outline="lightblue", width=2)

#persegi panjang
canvas.create_rectangle(200, 80, 350, 180, outline="lightpink", width=2)

#teks
canvas.create_text(200, 220, text="shelagenk", font=("Arial", 14))

root.mainloop()