import tkinter as tk
from tkinter import messagebox  

root = tk.Tk()
root.title("Tugas Integrasi ")
root.geometry("400x450")
root.configure(bg="pink")

def simpan_semua(): 
    # Logika Checkbutton 
    hobi = []
    if v_baca.get(): hobi.append("Membaca")
    if v_musik.get(): hobi.append("Musik")
    
    # Logika Radiobutton
    gender = v_gender.get()
    
    # Logika Scale 
    nilai = v_scale.get()
    
    # Logika Listbox 
    try:
        matkul = lb.get(lb.curselection())
    except:
        matkul = "Belum dipilih"

    # Menampilkan hasil akhir MessageBox 
    hasil = f"Hobi: {', '.join(hobi)}\nGender: {gender}\nNilai: {nilai}\nMatkul: {matkul}"
    messagebox.showinfo("Hasil Integrasi", hasil)



# 1. Checkbutton 
tk.Label(root, text="Fitur Tambahan:"
            ,fg="maroon"
            ,bg="white"
            , font=("Arial"
            , 12
            , "bold")).pack(pady=(20,10))
v_baca, v_musik = tk.IntVar(), tk.IntVar()
tk.Checkbutton(root, text="Membaca"
                , variable=v_baca).pack()
tk.Checkbutton(root, text="Musik"
                , variable=v_musik).pack()

# 2. Radiobutton  
tk.Label(root, text="Kategori:"
            , fg="maroon"
            , bg="white"
            , font=("Arial"
            , 12
            , "bold")).pack(pady=5)
v_gender = tk.StringVar(value="Laki-laki")
tk.Radiobutton(root, text="Laki-laki"
                , variable=v_gender
                , value="Laki-laki").pack()
tk.Radiobutton(root, text="Perempuan"
                , variable=v_gender
                , value="Perempuan").pack()

# 3. Scale 
tk.Label(root, text="Tingkat Penilaian:"
            , fg="maroon"
            , bg="white"
            , font=("Arial"
            , 12
            , "bold")).pack(pady=5)
v_scale = tk.IntVar()
tk.Scale(root, from_=0
            ,length=200
            , to=100
            , orient=tk.HORIZONTAL
            , variable=v_scale).pack()

# 4. Listbox dan Scrollbar 
tk.Label(root, text="Pilih Data:"
            , fg="maroon"
            , bg="white"
            , font=("Arial"
            , 12
            , "bold")).pack(pady=5)
f_lb = tk.Frame(root)
f_lb.pack()
sb = tk.Scrollbar(f_lb)
lb = tk.Listbox(f_lb, yscrollcommand=sb.set, height=5)
for i in range(1, 16): lb.insert(tk.END, f"Data {i}")
sb.config(command=lb.yview)
lb.pack(side=tk.LEFT)
sb.pack(side=tk.RIGHT, fill=tk.Y)

# 5. Simpan 
tk.Button(root, text="SIMPAN HASIL"
            , command=simpan_semua
            , bg="maroon"
            , fg="white").pack(pady=20)

root.mainloop()