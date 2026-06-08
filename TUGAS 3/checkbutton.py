import tkinter as tk
root = tk.Tk()
root.title(" Checkbutton")
root.geometry("300x200")
root.configure(bg="pink")

def tampilkan_pilihan():
    pilihan = []
    if var_membaca.get() == 1:
        pilihan.append("Membaca")
    if var_olahraga.get() == 1:
        pilihan.append("Olahraga")
    if var_musik.get() == 1:
        pilihan.append("Musik")
    
    # hasil label
    if pilihan:
        label_hasil.config(text="Hobi yang dipilih: " + ", ".join(pilihan))
    else:
        label_hasil.config(text="Belum ada hobi yang dipilih")


tk.Label(root, text="Pilih Hobi Kamu:",bg="pink",fg="maroon", font=("ariel", 15, "bold")).pack(pady=10)

# checkbutton menggunakan variabel intvar 
var_membaca = tk.IntVar()
var_olahraga = tk.IntVar()
var_musik = tk.IntVar()

# checkbutton 
tk.Checkbutton(root, text="Membaca",bg="pink", variable=var_membaca).pack(anchor="w", padx=50)
tk.Checkbutton(root, text="Olahraga",bg="pink", variable=var_olahraga).pack(anchor="w", padx=50)
tk.Checkbutton(root, text="Musik",bg="pink", variable=var_musik).pack(anchor="w", padx=50)

# Tombol Tampilkan 
btn_tampilkan = tk.Button(root,bg="maroon", fg="white", text="Tampilkan", command=tampilkan_pilihan)
btn_tampilkan.pack(pady=10)

# hasil pilihan
label_hasil = tk.Label(root,fg="red", text="")
label_hasil.pack()

root.mainloop()