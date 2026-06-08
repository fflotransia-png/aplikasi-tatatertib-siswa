import tkinter as tk

root = tk.Tk()
root.title("lana.code")
root.geometry("400x300")

#frame atas
frame_atas = tk.Frame(root, bg="pink", height=50)
frame_atas.pack(fill=tk.X)

judul = tk.Label(frame_atas, text="SHEILA ON 7", bg="lightpink", font=("Arial", 16))
judul.pack(pady=10)

#frame isi
frame_bawah = tk.Frame(root)
frame_bawah.pack(fill=tk.BOTH, expand=True)

#frame menu
frame_kiri = tk.Frame(frame_bawah, bg="lightpink", width=100)
frame_kiri.pack(side=tk.LEFT, fill=tk.Y)

btn1 = tk.Button(frame_kiri, text="SO7")
btn1.pack(padx=10, pady=10)

btn2 = tk.Button(frame_kiri, text="sheila")
btn2.pack(padx=10, pady=10)

#frame form
frame_kanan = tk.Frame(frame_bawah, bg="white")
frame_kanan.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

#form grid
tk.Label(frame_kanan, text="album").grid(row=0, column=0, padx=10, pady=10)
tk.Entry(frame_kanan).grid(row=0, column=1, padx=10, pady=10)

tk.Label(frame_kanan, text="lagu").grid(row=1, column=0, padx=10, pady=10)
tk.Entry(frame_kanan).grid(row=1, column=1, padx=10, pady=10)

root.mainloop()