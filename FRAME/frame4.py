import tkinter as tk

root = tk.Tk()
root.title("Aplikasi Gambar")
root.geometry("600x400")

#header
frame_header = tk.Frame(root, bg="lightpink", height=50)
frame_header.pack(fill=tk.X)

judul = tk.Label(frame_header, text="element", bg="lightpink", font=("Arial", 16))
judul.pack(pady=10)

#body
frame_body = tk.Frame(root)
frame_body.pack(fill=tk.BOTH, expand=True)

#sidebar
frame_sidebar = tk.Frame(frame_body, bg="lightgray", width=150)
frame_sidebar.pack(side=tk.LEFT, fill=tk.Y)

#canvas
frame_main = tk.Frame(frame_body)
frame_main.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

canvas = tk.Canvas(frame_main, bg="white")
canvas.pack(fill=tk.BOTH, expand=True)

#fungsi
def gambar_garis():
    canvas.create_line(50, 50, 200, 50, fill="maroon", width=2)

def gambar_lingkaran():
    canvas.create_oval(50, 80, 150, 180, outline="pink", width=2)

def clear_canvas():
    canvas.delete("all")

#tombol
btn_garis = tk.Button(frame_sidebar, text="Gambar Garis", command=gambar_garis)
btn_garis.pack(padx=10, pady=10, fill=tk.X)

btn_lingkaran = tk.Button(frame_sidebar, text="Gambar Lingkaran", command=gambar_lingkaran)
btn_lingkaran.pack(padx=10, pady=10, fill=tk.X)

btn_clear = tk.Button(frame_sidebar, text="Clear Canvas", command=clear_canvas)
btn_clear.pack(padx=10, pady=10, fill=tk.X)

root.mainloop()