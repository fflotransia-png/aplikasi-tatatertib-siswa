import tkinter as tk
from tkinter import *

def tampilkan_data():
    # ambil data dari entry
    nama = entry_nama.get()
    nim = entry_nim.get()
    prodi = entry_prodi.get()

    # buat window baru
    root_hasil = Toplevel(root)
    root_hasil.title("Hasil Data")
    root_hasil.geometry("300x200")

    hasil = f"Nama: {nama}\nNIM: {nim}\nProdi: {prodi}"

    label_hasil = Label(root_hasil,
                        text=hasil,
                        font=("courier", 12, "bold"),
                        relief="sunken",
                        bd=3,
                        width=30,
                        height=10,
                        justify="left",
                        bg="pink")
    label_hasil.pack(pady=20)

#buat window utama
root = Tk()
root.title("Form Data Mahasiswa")
root.geometry("400x300")

# JUDUL
label_judul = Label(root, text="FORM DATA MAHASISWA",
                    font=("segoe", 16, "bold"),
                    fg="maroon",
                    pady=10)
label_judul.pack()

# INPUT NAMA
Label(root, text="Nama:").pack()
entry_nama = Entry(root, relief="ridge",
                bd=3,
                width=30,
                bg="pink",)
entry_nama.pack(pady=5)

# INPUT NIM
Label(root, text="NIM:").pack()
entry_nim = Entry(root, relief="ridge",
                width=30,
                bg="pink",
                bd=3,
                fg="maroon")
entry_nim.pack(pady=5)

# INPUT PROGRAM STUDI
Label(root, text="Program Studi:").pack()
entry_prodi = Entry(root, relief="ridge",
                    bd=3,
                    width=30,
                    bg="pink")
entry_prodi.pack(pady=5)

# BUTTON
btn_tampil = Button(root,
                    text="Tampilkan Data",
                    command=tampilkan_data,
                    bg="maroon", 
                    fg="white",
                    activebackground="pink")
btn_tampil.pack(pady=20)

root.mainloop()