import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
import hashlib


# =========================
# DATABASE
# =========================

def koneksi_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="db_tatatertib"
    )


# =========================
# LOGIN
# =========================

def login():

    username = entry_user.get()
    password = entry_pass.get()

    hash_password = hashlib.sha256(
        password.encode()
    ).hexdigest()


    db = koneksi_db()
    cursor = db.cursor()

    cursor.execute(
        """
        SELECT username, role
        FROM users
        WHERE username=%s
        AND password_hash=%s
        """,
        (username, hash_password)
    )

    hasil = cursor.fetchone()

    cursor.close()
    db.close()


    if hasil:

        root.destroy()

        dashboard(
            hasil[0],
            hasil[1]
        )

    else:

        messagebox.showerror(
            "Login",
            "Username / Password salah"
        )



# =========================
# DATA SISWA
# =========================

def halaman_siswa():

    win = tk.Toplevel()
    win.title("Data Siswa")
    win.geometry("850x550")


    frame = tk.Frame(win)
    frame.pack(pady=10)


    tk.Label(frame,text="NIS").grid(row=0,column=0)
    tk.Label(frame,text="Nama").grid(row=1,column=0)
    tk.Label(frame,text="Kelas").grid(row=2,column=0)
    tk.Label(frame,text="JK").grid(row=3,column=0)
    tk.Label(frame,text="Alamat").grid(row=4,column=0)



    nis = ttk.Entry(frame)
    nama = ttk.Entry(frame)
    kelas = ttk.Entry(frame)
    jk = ttk.Entry(frame)
    alamat = ttk.Entry(frame)


    nis.grid(row=0,column=1)
    nama.grid(row=1,column=1)
    kelas.grid(row=2,column=1)
    jk.grid(row=3,column=1)
    alamat.grid(row=4,column=1)



    tabel = ttk.Treeview(
        win,
        columns=("nis","nama","kelas","jk","alamat"),
        show="headings"
    )


    for x in ("nis","nama","kelas","jk","alamat"):
        tabel.heading(x,text=x.upper())


    tabel.pack(
        fill="both",
        expand=True,
        padx=20
    )



    def tampil():

        tabel.delete(*tabel.get_children())

        db=koneksi_db()
        cursor=db.cursor()

        cursor.execute(
            "SELECT nis,nama,kelas,jk,alamat FROM siswa"
        )

        for data in cursor.fetchall():
            tabel.insert(
                "",
                "end",
                values=data
            )


        db.close()



    def tambah():

        db=koneksi_db()
        cursor=db.cursor()


        cursor.execute(
            """
            INSERT INTO siswa
            (nis,nama,kelas,jk,alamat)
            VALUES(%s,%s,%s,%s,%s)
            """,
            (
                nis.get(),
                nama.get(),
                kelas.get(),
                jk.get(),
                alamat.get()
            )
        )


        db.commit()
        db.close()


        tampil()

        messagebox.showinfo(
            "Sukses",
            "Data ditambahkan"
        )



    def pilih(event):

        data=tabel.item(
            tabel.focus()
        )["values"]

        if data:

            nis.delete(0,tk.END)
            nama.delete(0,tk.END)
            kelas.delete(0,tk.END)
            jk.delete(0,tk.END)
            alamat.delete(0,tk.END)


            nis.insert(0,data[0])
            nama.insert(0,data[1])
            kelas.insert(0,data[2])
            jk.insert(0,data[3])
            alamat.insert(0,data[4])



    def update():

        db=koneksi_db()
        cursor=db.cursor()


        cursor.execute(
            """
            UPDATE siswa
            SET nama=%s,
            kelas=%s,
            jk=%s,
            alamat=%s
            WHERE nis=%s
            """,
            (
                nama.get(),
                kelas.get(),
                jk.get(),
                alamat.get(),
                nis.get()
            )
        )


        db.commit()
        db.close()

        tampil()



    def hapus():

        db=koneksi_db()
        cursor=db.cursor()


        cursor.execute(
            "DELETE FROM siswa WHERE nis=%s",
            (nis.get(),)
        )


        db.commit()
        db.close()


        tampil()



    tabel.bind(
        "<ButtonRelease-1>",
        pilih
    )



    ttk.Button(
        frame,
        text="Tambah",
        command=tambah
    ).grid(row=5,column=0)


    ttk.Button(
        frame,
        text="Update",
        command=update
    ).grid(row=5,column=1)


    ttk.Button(
        frame,
        text="Hapus",
        command=hapus
    ).grid(row=5,column=2)


    tampil()

# =========================
# DASHBOARD
# =========================

def dashboard(user,role):

    app=tk.Tk()
    app.geometry("850x500")
    app.title("Tata Tertib")


    sidebar=tk.Frame(
        app,
        bg="#1E293B",
        width=200
    )

    sidebar.pack(
        side="left",
        fill="y"
    )


    tk.Label(
        sidebar,
        text="TATA\nTERTIB",
        fg="white",
        bg="#1E293B",
        font=("Segoe UI",20,"bold")
    ).pack(pady=30)



    tk.Button(
        sidebar,
        text="Data Siswa",
        command=halaman_siswa,
        width=20
    ).pack(pady=10)



    tk.Label(
        app,
        text="Dashboard\n\n"+user,
        font=("Segoe UI",20)
    ).pack(pady=80)



    app.mainloop()



# =========================
# LOGIN WINDOW
# =========================


root=tk.Tk()

root.geometry("400x350")
root.title("Login")


tk.Label(
    root,
    text="LOGIN",
    font=("Segoe UI",20,"bold")
).pack(pady=20)


entry_user=ttk.Entry(root)
entry_user.pack(pady=10)


entry_pass=ttk.Entry(
    root,
    show="*"
)
entry_pass.pack(pady=10)


ttk.Button(
    root,
    text="LOGIN",
    command=login
).pack(pady=20)

root.mainloop()

