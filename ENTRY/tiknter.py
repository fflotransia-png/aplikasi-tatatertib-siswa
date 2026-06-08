import tkinter as tk

root = tk.Tk()
root.title("B1 Layout Dasar")
root.geometry("400x200")

#pack
frame_pack = tk.Frame(root, bg="maroon")
frame_pack.pack(fill=tk.X)

btn1 = tk.Button(root, text="Tombol Pack",fg="white")
btn1.pack(side="top", padx=10, pady=5) 

#grid
frame_grid = tk.Frame(root, bg="magenta")
frame_grid.pack(fill=tk.X)

btn2 = tk.Button(root, text="Tombol Grid", fg="white")
btn2.grid(row=1, column=0, padx=10, pady=5) 

#place
frame_pack = tk.Frame(root, bg="pink", height=100)
frame_pack.pack(fill=tk.BOTH, expand=True)

btn3 = tk.Button(root, text="Tombol Place", bg="blue", fg="white")
btn3.place(x=15, y=15) 

root.mainloop()