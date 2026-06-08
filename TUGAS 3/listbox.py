import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title(" Listbox")
root.geometry("350x250")
root.configure(bg="pink")

def tampilkan_item():
    try:
        indeks = listbox.curselection()     #Mengambil item yang sedang dipilih
        item = listbox.get(indeks)          #Mengambil teks berdasarkan item tersebut
        label_hasil.config(text=f"Mata Kuliah: {item}")
    except:
        messagebox.showwarning("Peringatan", "Silakan pilih salah satu mata kuliah!")



tk.Label(root, text="Daftar Mata Kuliah:",bg="pink",fg="maroon", font=("ariel", 15, "bold")).pack(pady=5)

# listbox mata kuliah
listbox = tk.Listbox(root,
                        width=50,
                        height=7,
                        bg="white",
                        justify="left")
daftar_matkul = ["Pemrograman Visual", "Basis Data", "Jaringan Komputer", "Sistem Operasi", "Kecerdasan Buatan"]

for matkul in daftar_matkul:
    listbox.insert(tk.END, matkul)

listbox.pack(pady=10)

# Tombol item yang dipilih
btn_pilih = tk.Button(root,bg="maroon", fg="white", text="Tampilkan Pilihan", command=tampilkan_item)
btn_pilih.pack(pady=5)

# hasil pilihan
label_hasil = tk.Label(root, text="", fg="red")
label_hasil.pack(pady=10)

root.mainloop()