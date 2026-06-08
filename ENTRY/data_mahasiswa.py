import tkinter as tk

# Membuat jendela utama
root = tk.Tk()
root.title("Form Data Mahasiswa")
root.geometry("300x400")
root.configure(bg="#f4f4f9")

# Membuat Label Judul
label_judul = tk.Label(root, 
                    text="FORM DATA MAHASISWA", 
                    font=("Arial", 16, "bold"), 
                    fg="blue", 
                    bg="lightgray")
label_judul.pack(pady=40)


# Membuat Label Input dan Entry
#Nama
tk.Label(root, text="Nama").pack()
entry_nama = tk.Entry(root, width=25, 
                    justify="left", 
                    bg="white") 
entry_nama.pack(pady=10)

#nim
tk.Label(root, text="NIM").pack()
entry_nim = tk.Entry(root, 
                    width=25,
                    justify="center",
                    bg="lightblue") 
entry_nim.pack(pady=10)

#program studi
tk.Label(root, text="Program Studi").pack()
entry_prodi = tk.Entry(root, 
                    width=25,
                    justify="left",
                    bg="lightgreen") 
entry_prodi.pack(pady=10)

# Membuat ouput
output_label = tk.Label(root,)
output_label.pack(pady=10)


# Membuat Button 
def tampilkan_data():
    nama = entry_nama.get()
    nim = entry_nim.get()
    prodi = entry_prodi.get()
    output_label.config(text=f"Nama: {nama}\nNIM: {nim}\nProdi: {prodi}")

button_tampil = tk.Button(root,
                        text="Tampilkan Data",
                        command=tampilkan_data, 
                        bg="blue")
button_tampil.pack(pady=5)

# Menjalankan program
root.mainloop()