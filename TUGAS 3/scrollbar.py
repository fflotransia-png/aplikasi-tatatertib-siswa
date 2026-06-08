import tkinter as tk

root = tk.Tk()
root.title("Bagian 5 - Scrollbar")
root.geometry("400x300")
root.configure(bg="pink")

tk.Label(root, text="Navigasi Data:",bg="pink", fg="maroon", font=("Arial", 15, "bold")).pack(pady=10,)

#  Frame 
frame = tk.Frame(root,bg="white", bd=2, relief=tk.SUNKEN)
frame.pack(fill="x", expand=True, padx=10, pady=5)

# Scrollbar
scrollbar = tk.Scrollbar(frame, orient=tk.VERTICAL)

# Membuat listbox dan menghubungkannya ke scrollbar 
listbox = tk.Listbox(frame, yscrollcommand=scrollbar.set, height=10)

# 15 data agar scrollbar terlihat fungsinya 
for i in range(1, 21):
    listbox.insert(tk.END, f"Data Mahasiswa ke-{i}")

# Menghubungkan scrollbar kembali ke listbox 
scrollbar.config(command=listbox.yview)

# Menampilkan widget
listbox.pack(side=tk.LEFT)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

root.mainloop()