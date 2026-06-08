import tkinter as tk

root = tk.Tk()
root.title("Layout Dasar")
root.geometry("300x200")

#PACK
frame_pack = tk.Frame(root, bg="white")
frame_pack.pack(fill=tk.X)

btn1 = tk.Button(frame_pack, text="PACK", bg="lightblue")
btn1.pack(side=tk.LEFT, padx=10, pady=10)

#GRID
frame_grid = tk.Frame(root, bg="white")
frame_grid.pack(fill=tk.X)

btn2 = tk.Button(frame_grid, text="GRID", bg="lightyellow")
btn2.grid(row=0, column=0, padx=10, pady=10)

#PLACE
frame_place = tk.Frame(root, bg="white", height=100)
frame_place.pack(fill=tk.BOTH, expand=True)

btn3 = tk.Button(frame_place, text="PLACE", bg="pink")
btn3.place(x=10, y=10)

root.mainloop()