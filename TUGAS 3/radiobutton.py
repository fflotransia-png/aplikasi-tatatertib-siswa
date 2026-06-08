import tkinter as tk
root = tk.Tk()
root.title("Radiobutton")
root.geometry("250x200")
root.configure(bg="pink")

def tampilkan_gender():  # Mengambil nilai dari variabel stringVar
    pilihan = var_gender.get()
    label_hasil.config(text=f"Jenis Kelamin dipilih: {pilihan}")


tk.Label(root, text="Pilih Jenis Kelamin:",bg="pink",fg="maroon", font=("ariel", 15, "bold")).pack(pady=10)

# radiobuuton menggunkan variabel StringVar
var_gender = tk.StringVar(value="Laki-laki")

# Radiobutton
tk.Radiobutton(root,bg="pink", text="Laki-laki", variable=var_gender, value="Laki-laki", command=tampilkan_gender).pack(anchor="w", padx=50)
tk.Radiobutton(root, bg="pink", text="Perempuan", variable=var_gender, value="Perempuan", command=tampilkan_gender).pack(anchor="w", padx=50)
tk.Radiobutton(root, bg="pink", text="Lainnya", variable=var_gender, value="Lainnya", command=tampilkan_gender).pack(anchor="w", padx=50)

#  hasil pilihan 
label_hasil = tk.Label(root,fg="red", text="Jenis Kelamin dipilih: Laki-laki")
label_hasil.pack(pady=20)

root.mainloop()