import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from PIL import Image, ImageTk
import json
import os

# ==================== BACKEND SIMULASI ====================
class Database:
    def __init__(self):
        self.data_file = "school_data.json"
        self.load_data()
    
    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                data = json.load(f)
                self.siswa = data.get('siswa', [])
                self.pelanggaran = data.get('pelanggaran', [])
                self.riwayat = data.get('riwayat', [])
        else:
            self.siswa = []
            self.pelanggaran = [
                {"kode": "P001", "nama": "Terlambat", "poin": 10},
                {"kode": "P002", "nama": "Tidak memakai seragam", "poin": 15},
                {"kode": "P003", "nama": "Membuang sampah sembarangan", "poin": 5}
            ]
            self.riwayat = []
            self.save_data()
    
    def save_data(self):
        with open(self.data_file, 'w') as f:
            json.dump({
                'siswa': self.siswa,
                'pelanggaran': self.pelanggaran,
                'riwayat': self.riwayat
            }, f, indent=4)
    
    def get_siswa(self):
        return self.siswa
    
    def add_siswa(self, siswa):
        self.siswa.append(siswa)
        self.save_data()
    
    def update_siswa(self, index, siswa):
        self.siswa[index] = siswa
        self.save_data()
    
    def delete_siswa(self, index):
        self.siswa.pop(index)
        self.save_data()
    
    def get_pelanggaran(self):
        return self.pelanggaran
    
    def add_pelanggaran(self, pelanggaran):
        self.pelanggaran.append(pelanggaran)
        self.save_data()
    
    def update_pelanggaran(self, index, pelanggaran):
        self.pelanggaran[index] = pelanggaran
        self.save_data()
    
    def delete_pelanggaran(self, index):
        self.pelanggaran.pop(index)
        self.save_data()
    
    def add_riwayat(self, riwayat):
        self.riwayat.append(riwayat)
        self.save_data()
    
    def get_riwayat(self):
        return self.riwayat
    
    def get_riwayat_by_siswa(self, nis):
        return [r for r in self.riwayat if r['nis'] == nis]
    
    def get_total_poin(self, nis):
        total = sum([r['poin'] for r in self.riwayat if r['nis'] == nis])
        return total

db = Database()

# ==================== LOGIN FRAME ====================
class LoginFrame(tk.Frame):
    def __init__(self, parent, on_login_success):
        super().__init__(parent, bg="#f0f2f5")
        self.on_login_success = on_login_success
        
        # Container tengah
        container = tk.Frame(self, bg="white", relief="flat", bd=0)
        container.place(relx=0.5, rely=0.5, anchor="center", width=400, height=450)
        
        # Logo/Icon
        try:
            img = Image.open("logo.png")
            img = img.resize((100, 100), Image.Resampling.LANCZOS)
            self.logo = ImageTk.PhotoImage(img)
            tk.Label(container, image=self.logo, bg="white").pack(pady=20)
        except:
            tk.Label(container, text="🏫", font=("Segoe UI", 60), bg="white").pack(pady=20)
        
        tk.Label(container, text="SMK MODERN", font=("Segoe UI", 16, "bold"), 
                bg="white", fg="#1e3a8a").pack()
        tk.Label(container, text="Sistem Pencatatan Pelanggaran", 
                font=("Segoe UI", 10), bg="white", fg="#6b7280").pack(pady=(0, 30))
        
        # Form login
        form_frame = tk.Frame(container, bg="white")
        form_frame.pack(padx=40, fill="both")
        
        tk.Label(form_frame, text="Username", font=("Segoe UI", 10), 
                bg="white", fg="#374151").pack(anchor="w", pady=(0, 5))
        self.username_entry = tk.Entry(form_frame, font=("Segoe UI", 11), 
                                    bg="#f9fafb", relief="solid", bd=1)
        self.username_entry.pack(fill="x", pady=(0, 15), ipady=8)
        
        tk.Label(form_frame, text="Password", font=("Segoe UI", 10), 
                bg="white", fg="#374151").pack(anchor="w", pady=(0, 5))
        self.password_entry = tk.Entry(form_frame, show="*", font=("Segoe UI", 11), 
                                    bg="#f9fafb", relief="solid", bd=1)
        self.password_entry.pack(fill="x", pady=(0, 20), ipady=8)
        
        # Tombol
        btn_frame = tk.Frame(form_frame, bg="white")
        btn_frame.pack(fill="x")
        
        tk.Button(btn_frame, text="Login", command=self.login, 
                bg="#2563eb", fg="white", font=("Segoe UI", 11, "bold"),
                relief="flat", cursor="hand2").pack(side="left", expand=True, padx=(0, 5), ipady=8)
        tk.Button(btn_frame, text="Keluar", command=self.quit_app, 
                bg="#ef4444", fg="white", font=("Segoe UI", 11, "bold"),
                relief="flat", cursor="hand2").pack(side="left", expand=True, padx=(5, 0), ipady=8)
    
    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if username == "admin" and password == "admin123":
            self.on_login_success()
        else:
            messagebox.showerror("Error", "Username atau password salah!")
    
    def quit_app(self):
        self.master.quit()

# ==================== DASHBOARD UTAMA ====================
class Dashboard(tk.Tk):
    def __init__(self):
        super().__init__()
        
        self.title("Sistem Pencatatan Pelanggaran Tata Tertib Siswa")
        self.geometry("1280x720")
        self.configure(bg="#f3f4f6")
        
        # Variabel untuk menyimpan frame aktif
        self.current_frame = None
        
        # Tampilkan login terlebih dahulu
        self.show_login()
    
    def show_login(self):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = LoginFrame(self, self.show_main_app)
        self.current_frame.pack(fill="both", expand=True)
    
    def show_main_app(self):
        self.current_frame.destroy()
        self.create_main_ui()
    
    def create_main_ui(self):
        # Main container
        self.main_container = tk.Frame(self, bg="#f3f4f6")
        self.main_container.pack(fill="both", expand=True)
        
        # Sidebar
        self.sidebar = tk.Frame(self.main_container, bg="#1e3a8a", width=250)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)
        
        # Logo sidebar
        try:
            img = Image.open("logo.png")
            img = img.resize((50, 50), Image.Resampling.LANCZOS)
            self.logo_sidebar = ImageTk.PhotoImage(img)
            tk.Label(self.sidebar, image=self.logo_sidebar, bg="#1e3a8a").pack(pady=20)
        except:
            tk.Label(self.sidebar, text="🏫", font=("Segoe UI", 40), 
                    bg="#1e3a8a", fg="white").pack(pady=20)
        
        tk.Label(self.sidebar, text="SMK MODERN", font=("Segoe UI", 14, "bold"),
                bg="#1e3a8a", fg="white").pack()
        
        # Menu items
        menus = [
            ("📊 Dashboard", self.show_dashboard),
            ("👨‍🎓 Data Siswa", self.show_data_siswa),
            ("⚠️ Data Pelanggaran", self.show_data_pelanggaran),
            ("✏️ Input Pelanggaran", self.show_input_pelanggaran),
            ("📜 Riwayat Pelanggaran", self.show_riwayat),
            ("📄 Surat Peringatan", self.show_surat_peringatan),
            ("📈 Laporan", self.show_laporan),
            ("🚪 Logout", self.show_login)
        ]
        
        for text, command in menus:
            btn = tk.Button(self.sidebar, text=text, command=command,
                        bg="#1e3a8a", fg="white", font=("Segoe UI", 11),
                        relief="flat", anchor="w", padx=20, pady=12,
                        activebackground="#2563eb", activeforeground="white")
            btn.pack(fill="x")
        
        # Content area
        self.content_area = tk.Frame(self.main_container, bg="#f3f4f6")
        self.content_area.pack(side="left", fill="both", expand=True)
        
        # Tampilkan dashboard awal
        self.show_dashboard()
    
    def clear_content(self):
        for widget in self.content_area.winfo_children():
            widget.destroy()
    
    def show_dashboard(self):
        self.clear_content()
        
        # Header
        header = tk.Frame(self.content_area, bg="white", height=80)
        header.pack(fill="x", padx=20, pady=20)
        header.pack_propagate(False)
        
        tk.Label(header, text="Dashboard", font=("Segoe UI", 24, "bold"),
                bg="white", fg="#1e3a8a").pack(side="left", padx=20, pady=20)
        
        # Cards
        cards_frame = tk.Frame(self.content_area, bg="#f3f4f6")
        cards_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        cards = [
            ("Total Siswa", len(db.get_siswa()), "#3b82f6"),
            ("Total Pelanggaran", len(db.get_pelanggaran()), "#10b981"),
            ("Total Kejadian", len(db.get_riwayat()), "#f59e0b"),
        ]
        
        for i, (title, value, color) in enumerate(cards):
            card = tk.Frame(cards_frame, bg="white", relief="flat", bd=1)
            card.grid(row=0, column=i, padx=10, pady=10, sticky="nsew")
            
            tk.Label(card, text=title, font=("Segoe UI", 12), 
                    bg="white", fg="#6b7280").pack(anchor="w", padx=20, pady=(20, 5))
            tk.Label(card, text=str(value), font=("Segoe UI", 36, "bold"),
                    bg="white", fg=color).pack(anchor="w", padx=20, pady=(0, 20))
            
            cards_frame.grid_columnconfigure(i, weight=1)
    
    def show_data_siswa(self):
        self.clear_content()
        
        # Header
        header = tk.Frame(self.content_area, bg="white")
        header.pack(fill="x", padx=20, pady=20)
        tk.Label(header, text="Data Siswa", font=("Segoe UI", 20, "bold"),
                bg="white", fg="#1e3a8a").pack(side="left", padx=20, pady=15)
        
        # Form
        form_frame = tk.Frame(self.content_area, bg="white", relief="flat", bd=1)
        form_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        fields = [
            ("NIS", "nis_entry"), ("Nama Siswa", "nama_entry"),
            ("Kelas", "kelas_entry"), ("Jenis Kelamin", "jk_combo"),
            ("Alamat", "alamat_entry")
        ]
        
        self.form_vars = {}
        
        for i, (label, key) in enumerate(fields):
            tk.Label(form_frame, text=label, font=("Segoe UI", 10),
                    bg="white", fg="#374151").grid(row=i, column=0, padx=10, pady=10, sticky="w")
            
            if key == "jk_combo":
                var = tk.StringVar()
                combo = ttk.Combobox(form_frame, textvariable=var, values=["Laki-laki", "Perempuan"],
                                    font=("Segoe UI", 10), width=30)
                combo.grid(row=i, column=1, padx=10, pady=10)
                self.form_vars[key] = var
            else:
                entry = tk.Entry(form_frame, font=("Segoe UI", 10), width=32)
                entry.grid(row=i, column=1, padx=10, pady=10)
                self.form_vars[key] = entry
        
        # Buttons
        btn_frame = tk.Frame(form_frame, bg="white")
        btn_frame.grid(row=len(fields), column=0, columnspan=2, pady=20)
        
        tk.Button(btn_frame, text="Simpan", command=self.save_siswa,
                bg="#10b981", fg="white", font=("Segoe UI", 10, "bold"),
                relief="flat", padx=20, pady=8).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Edit", command=self.edit_siswa,
                bg="#f59e0b", fg="white", font=("Segoe UI", 10, "bold"),
                relief="flat", padx=20, pady=8).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Hapus", command=self.delete_siswa,
                bg="#ef4444", fg="white", font=("Segoe UI", 10, "bold"),
                relief="flat", padx=20, pady=8).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Reset", command=self.reset_siswa_form,
                bg="#6b7280", fg="white", font=("Segoe UI", 10, "bold"),
                relief="flat", padx=20, pady=8).pack(side="left", padx=5)
        
        # Table
        self.create_siswa_table()
    
    def create_siswa_table(self):
        # Frame untuk table dengan scrollbar
        table_frame = tk.Frame(self.content_area, bg="#f3f4f6")
        table_frame.pack(fill="both", expand=True, padx=20)
        
        scroll_y = ttk.Scrollbar(table_frame)
        scroll_y.pack(side="right", fill="y")
        
        self.siswa_tree = ttk.Treeview(table_frame, columns=("NIS", "Nama", "Kelas", "JK", "Alamat"),
                                    show="headings", yscrollcommand=scroll_y.set)
        scroll_y.config(command=self.siswa_tree.yview)
        
        columns = [("NIS", 100), ("Nama", 150), ("Kelas", 100), ("JK", 100), ("Alamat", 200)]
        for col, width in columns:
            self.siswa_tree.heading(col, text=col)
            self.siswa_tree.column(col, width=width)
        
        self.siswa_tree.pack(fill="both", expand=True)
        self.siswa_tree.bind("<<TreeviewSelect>>", self.on_siswa_select)
        
        self.refresh_siswa_table()
    
    def refresh_siswa_table(self):
        for item in self.siswa_tree.get_children():
            self.siswa_tree.delete(item)
        
        for siswa in db.get_siswa():
            self.siswa_tree.insert("", "end", values=(siswa['nis'], siswa['nama'],
                                                    siswa['kelas'], siswa['jk'], siswa['alamat']))
    
    def on_siswa_select(self, event):
        selection = self.siswa_tree.selection()
        if selection:
            values = self.siswa_tree.item(selection[0])['values']
            self.form_vars['nis_entry'].delete(0, tk.END)
            self.form_vars['nis_entry'].insert(0, values[0])
            self.form_vars['nama_entry'].delete(0, tk.END)
            self.form_vars['nama_entry'].insert(0, values[1])
            self.form_vars['kelas_entry'].delete(0, tk.END)
            self.form_vars['kelas_entry'].insert(0, values[2])
            self.form_vars['jk_combo'].set(values[3])
            self.form_vars['alamat_entry'].delete(0, tk.END)
            self.form_vars['alamat_entry'].insert(0, values[4])
    
    def save_siswa(self):
        nis = self.form_vars['nis_entry'].get()
        nama = self.form_vars['nama_entry'].get()
        kelas = self.form_vars['kelas_entry'].get()
        jk = self.form_vars['jk_combo'].get()
        alamat = self.form_vars['alamat_entry'].get()
        
        if not all([nis, nama, kelas, jk, alamat]):
            messagebox.showwarning("Peringatan", "Semua field harus diisi!")
            return
        
        if not nis.isdigit():
            messagebox.showwarning("Peringatan", "NIS harus berupa angka!")
            return
        
        siswa = {"nis": nis, "nama": nama, "kelas": kelas, "jk": jk, "alamat": alamat}
        db.add_siswa(siswa)
        self.refresh_siswa_table()
        self.reset_siswa_form()
        messagebox.showinfo("Sukses", "Data siswa berhasil disimpan!")
    
    def edit_siswa(self):
        selection = self.siswa_tree.selection()
        if not selection:
            messagebox.showwarning("Peringatan", "Pilih data yang akan diedit!")
            return
        
        index = self.siswa_tree.index(selection[0])
        nis = self.form_vars['nis_entry'].get()
        nama = self.form_vars['nama_entry'].get()
        kelas = self.form_vars['kelas_entry'].get()
        jk = self.form_vars['jk_combo'].get()
        alamat = self.form_vars['alamat_entry'].get()
        
        if not all([nis, nama, kelas, jk, alamat]):
            messagebox.showwarning("Peringatan", "Semua field harus diisi!")
            return
        
        siswa = {"nis": nis, "nama": nama, "kelas": kelas, "jk": jk, "alamat": alamat}
        db.update_siswa(index, siswa)
        self.refresh_siswa_table()
        self.reset_siswa_form()
        messagebox.showinfo("Sukses", "Data siswa berhasil diupdate!")
    
    def delete_siswa(self):
        selection = self.siswa_tree.selection()
        if not selection:
            messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus!")
            return
        
        if messagebox.askyesno("Konfirmasi", "Yakin ingin menghapus data ini?"):
            index = self.siswa_tree.index(selection[0])
            db.delete_siswa(index)
            self.refresh_siswa_table()
            self.reset_siswa_form()
            messagebox.showinfo("Sukses", "Data siswa berhasil dihapus!")
    
    def reset_siswa_form(self):
        for key, var in self.form_vars.items():
            if isinstance(var, tk.Entry):
                var.delete(0, tk.END)
            elif isinstance(var, tk.StringVar):
                var.set("")
    
    def show_data_pelanggaran(self):
        self.clear_content()
        
        # Header
        header = tk.Frame(self.content_area, bg="white")
        header.pack(fill="x", padx=20, pady=20)
        tk.Label(header, text="Data Pelanggaran", font=("Segoe UI", 20, "bold"),
                bg="white", fg="#1e3a8a").pack(side="left", padx=20, pady=15)
        
        # Form
        form_frame = tk.Frame(self.content_area, bg="white", relief="flat", bd=1)
        form_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        self.pelanggaran_vars = {}
        
        fields = [("Kode Pelanggaran", "kode_entry"), ("Nama Pelanggaran", "nama_entry"), ("Poin", "poin_entry")]
        
        for i, (label, key) in enumerate(fields):
            tk.Label(form_frame, text=label, font=("Segoe UI", 10),
                    bg="white", fg="#374151").grid(row=i, column=0, padx=10, pady=10, sticky="w")
            entry = tk.Entry(form_frame, font=("Segoe UI", 10), width=32)
            entry.grid(row=i, column=1, padx=10, pady=10)
            self.pelanggaran_vars[key] = entry
        
        # Buttons
        btn_frame = tk.Frame(form_frame, bg="white")
        btn_frame.grid(row=len(fields), column=0, columnspan=2, pady=20)
        
        tk.Button(btn_frame, text="Simpan", command=self.save_pelanggaran,
                bg="#10b981", fg="white", font=("Segoe UI", 10, "bold"),
                relief="flat", padx=20, pady=8).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Edit", command=self.edit_pelanggaran,
                bg="#f59e0b", fg="white", font=("Segoe UI", 10, "bold"),
                relief="flat", padx=20, pady=8).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Hapus", command=self.delete_pelanggaran,
                bg="#ef4444", fg="white", font=("Segoe UI", 10, "bold"),
                relief="flat", padx=20, pady=8).pack(side="left", padx=5)
        
        # Table
        table_frame = tk.Frame(self.content_area, bg="#f3f4f6")
        table_frame.pack(fill="both", expand=True, padx=20)
        
        scroll_y = ttk.Scrollbar(table_frame)
        scroll_y.pack(side="right", fill="y")
        
        self.pelanggaran_tree = ttk.Treeview(table_frame, columns=("Kode", "Nama", "Poin"),
                                            show="headings", yscrollcommand=scroll_y.set)
        scroll_y.config(command=self.pelanggaran_tree.yview)
        
        self.pelanggaran_tree.heading("Kode", text="Kode")
        self.pelanggaran_tree.heading("Nama", text="Nama Pelanggaran")
        self.pelanggaran_tree.heading("Poin", text="Poin")
        
        self.pelanggaran_tree.column("Kode", width=100)
        self.pelanggaran_tree.column("Nama", width=250)
        self.pelanggaran_tree.column("Poin", width=100)
        
        self.pelanggaran_tree.pack(fill="both", expand=True)
        self.pelanggaran_tree.bind("<<TreeviewSelect>>", self.on_pelanggaran_select)
        
        self.refresh_pelanggaran_table()
    
    def refresh_pelanggaran_table(self):
        for item in self.pelanggaran_tree.get_children():
            self.pelanggaran_tree.delete(item)
        
        for p in db.get_pelanggaran():
            self.pelanggaran_tree.insert("", "end", values=(p['kode'], p['nama'], p['poin']))
    
    def on_pelanggaran_select(self, event):
        selection = self.pelanggaran_tree.selection()
        if selection:
            values = self.pelanggaran_tree.item(selection[0])['values']
            self.pelanggaran_vars['kode_entry'].delete(0, tk.END)
            self.pelanggaran_vars['kode_entry'].insert(0, values[0])
            self.pelanggaran_vars['nama_entry'].delete(0, tk.END)
            self.pelanggaran_vars['nama_entry'].insert(0, values[1])
            self.pelanggaran_vars['poin_entry'].delete(0, tk.END)
            self.pelanggaran_vars['poin_entry'].insert(0, values[2])
    
    def save_pelanggaran(self):
        kode = self.pelanggaran_vars['kode_entry'].get()
        nama = self.pelanggaran_vars['nama_entry'].get()
        poin = self.pelanggaran_vars['poin_entry'].get()
        
        if not all([kode, nama, poin]):
            messagebox.showwarning("Peringatan", "Semua field harus diisi!")
            return
        
        if not poin.isdigit():
            messagebox.showwarning("Peringatan", "Poin harus berupa angka!")
            return
        
        pelanggaran = {"kode": kode, "nama": nama, "poin": int(poin)}
        db.add_pelanggaran(pelanggaran)
        self.refresh_pelanggaran_table()
        self.reset_pelanggaran_form()
        messagebox.showinfo("Sukses", "Data pelanggaran berhasil disimpan!")
    
    def edit_pelanggaran(self):
        selection = self.pelanggaran_tree.selection()
        if not selection:
            messagebox.showwarning("Peringatan", "Pilih data yang akan diedit!")
            return
        
        index = self.pelanggaran_tree.index(selection[0])
        kode = self.pelanggaran_vars['kode_entry'].get()
        nama = self.pelanggaran_vars['nama_entry'].get()
        poin = self.pelanggaran_vars['poin_entry'].get()
        
        if not all([kode, nama, poin]):
            messagebox.showwarning("Peringatan", "Semua field harus diisi!")
            return
        
        pelanggaran = {"kode": kode, "nama": nama, "poin": int(poin)}
        db.update_pelanggaran(index, pelanggaran)
        self.refresh_pelanggaran_table()
        self.reset_pelanggaran_form()
        messagebox.showinfo("Sukses", "Data pelanggaran berhasil diupdate!")
    
    def delete_pelanggaran(self):
        selection = self.pelanggaran_tree.selection()
        if not selection:
            messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus!")
            return
        
        if messagebox.askyesno("Konfirmasi", "Yakin ingin menghapus data ini?"):
            index = self.pelanggaran_tree.index(selection[0])
            db.delete_pelanggaran(index)
            self.refresh_pelanggaran_table()
            self.reset_pelanggaran_form()
            messagebox.showinfo("Sukses", "Data pelanggaran berhasil dihapus!")
    
    def reset_pelanggaran_form(self):
        for var in self.pelanggaran_vars.values():
            var.delete(0, tk.END)
    
    def show_input_pelanggaran(self):
        self.clear_content()
        
        # Header
        header = tk.Frame(self.content_area, bg="white")
        header.pack(fill="x", padx=20, pady=20)
        tk.Label(header, text="Input Pelanggaran", font=("Segoe UI", 20, "bold"),
                bg="white", fg="#1e3a8a").pack(side="left", padx=20, pady=15)
        
        # Form
        form_frame = tk.Frame(self.content_area, bg="white", relief="flat", bd=1)
        form_frame.pack(fill="x", padx=20, pady=20)
        
        # Combobox Siswa
        tk.Label(form_frame, text="Pilih Siswa", font=("Segoe UI", 10),
                bg="white", fg="#374151").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.siswa_combo = ttk.Combobox(form_frame, font=("Segoe UI", 10), width=40)
        self.siswa_combo.grid(row=0, column=1, padx=10, pady=10)
        
        # Combobox Pelanggaran
        tk.Label(form_frame, text="Pilih Pelanggaran", font=("Segoe UI", 10),
                bg="white", fg="#374151").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.pelanggaran_combo = ttk.Combobox(form_frame, font=("Segoe UI", 10), width=40)
        self.pelanggaran_combo.grid(row=1, column=1, padx=10, pady=10)
        
        # Tanggal
        tk.Label(form_frame, text="Tanggal", font=("Segoe UI", 10),
                bg="white", fg="#374151").grid(row=2, column=0, padx=10, pady=10, sticky="w")
        self.tanggal_entry = tk.Entry(form_frame, font=("Segoe UI", 10), width=40)
        self.tanggal_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.tanggal_entry.grid(row=2, column=1, padx=10, pady=10)
        
        # Keterangan
        tk.Label(form_frame, text="Keterangan", font=("Segoe UI", 10),
                bg="white", fg="#374151").grid(row=3, column=0, padx=10, pady=10, sticky="w")
        self.keterangan_entry = tk.Text(form_frame, font=("Segoe UI", 10), height=5, width=38)
        self.keterangan_entry.grid(row=3, column=1, padx=10, pady=10)
        
        # Tombol Simpan
        tk.Button(form_frame, text="Simpan Pelanggaran", command=self.save_pelanggaran_record,
                bg="#2563eb", fg="white", font=("Segoe UI", 11, "bold"),
                relief="flat", padx=30, pady=10).grid(row=4, column=0, columnspan=2, pady=20)
        
        self.refresh_combobox()
    
    def refresh_combobox(self):
        siswa_list = [f"{s['nis']} - {s['nama']}" for s in db.get_siswa()]
        self.siswa_combo['values'] = siswa_list
        
        pelanggaran_list = [f"{p['kode']} - {p['nama']} ({p['poin']} poin)" for p in db.get_pelanggaran()]
        self.pelanggaran_combo['values'] = pelanggaran_list
    
    def save_pelanggaran_record(self):
        if not self.siswa_combo.get():
            messagebox.showwarning("Peringatan", "Pilih siswa terlebih dahulu!")
            return
        
        if not self.pelanggaran_combo.get():
            messagebox.showwarning("Peringatan", "Pilih pelanggaran terlebih dahulu!")
            return
        
        nis = self.siswa_combo.get().split(" - ")[0]
        pelanggaran_text = self.pelanggaran_combo.get()
        kode = pelanggaran_text.split(" - ")[0]
        
        # Cari data pelanggaran
        pelanggaran_data = next((p for p in db.get_pelanggaran() if p['kode'] == kode), None)
        
        if pelanggaran_data:
            riwayat = {
                "nis": nis,
                "kode_pelanggaran": kode,
                "nama_pelanggaran": pelanggaran_data['nama'],
                "poin": pelanggaran_data['poin'],
                "tanggal": self.tanggal_entry.get(),
                "keterangan": self.keterangan_entry.get("1.0", tk.END).strip()
            }
            db.add_riwayat(riwayat)
            messagebox.showinfo("Sukses", "Pelanggaran berhasil dicatat!")
            self.keterangan_entry.delete("1.0", tk.END)
            self.siswa_combo.set("")
            self.pelanggaran_combo.set("")
    
    def show_riwayat(self):
        self.clear_content()
        
        header = tk.Frame(self.content_area, bg="white")
        header.pack(fill="x", padx=20, pady=20)
        tk.Label(header, text="Riwayat Pelanggaran", font=("Segoe UI", 20, "bold"),
                bg="white", fg="#1e3a8a").pack(side="left", padx=20, pady=15)
        
        # Filter
        filter_frame = tk.Frame(self.content_area, bg="white", relief="flat", bd=1)
        filter_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        tk.Label(filter_frame, text="Filter NIS:", font=("Segoe UI", 10),
                bg="white").pack(side="left", padx=10, pady=10)
        self.filter_nis = tk.Entry(filter_frame, font=("Segoe UI", 10), width=20)
        self.filter_nis.pack(side="left", padx=10, pady=10)
        tk.Button(filter_frame, text="Tampilkan Semua", command=self.show_all_riwayat,
                bg="#2563eb", fg="white", relief="flat", padx=15, pady=5).pack(side="left", padx=10)
        
        # Table
        table_frame = tk.Frame(self.content_area, bg="#f3f4f6")
        table_frame.pack(fill="both", expand=True, padx=20)
        
        scroll_y = ttk.Scrollbar(table_frame)
        scroll_y.pack(side="right", fill="y")
        
        self.riwayat_tree = ttk.Treeview(table_frame, columns=("Tanggal", "NIS", "Nama", "Pelanggaran", "Poin", "Keterangan"),
                                        show="headings", yscrollcommand=scroll_y.set)
        scroll_y.config(command=self.riwayat_tree.yview)
        
        columns = [("Tanggal", 100), ("NIS", 100), ("Nama", 150), ("Pelanggaran", 200), ("Poin", 80), ("Keterangan", 200)]
        for col, width in columns:
            self.riwayat_tree.heading(col, text=col)
            self.riwayat_tree.column(col, width=width)
        
        self.riwayat_tree.pack(fill="both", expand=True)
        self.show_all_riwayat()
    
    def show_all_riwayat(self):
        for item in self.riwayat_tree.get_children():
            self.riwayat_tree.delete(item)
        
        for r in db.get_riwayat():
            siswa = next((s for s in db.get_siswa() if s['nis'] == r['nis']), None)
            nama_siswa = siswa['nama'] if siswa else "Tidak dikenal"
            self.riwayat_tree.insert("", "end", values=(r['tanggal'], r['nis'], nama_siswa,
                                                        r['nama_pelanggaran'], r['poin'], r['keterangan']))
    
    def show_surat_peringatan(self):
        self.clear_content()
        
        header = tk.Frame(self.content_area, bg="white")
        header.pack(fill="x", padx=20, pady=20)
        tk.Label(header, text="Surat Peringatan", font=("Segoe UI", 20, "bold"),
                bg="white", fg="#1e3a8a").pack(side="left", padx=20, pady=15)
        
        # Table
        table_frame = tk.Frame(self.content_area, bg="#f3f4f6")
        table_frame.pack(fill="both", expand=True, padx=20)
        
        scroll_y = ttk.Scrollbar(table_frame)
        scroll_y.pack(side="right", fill="y")
        
        self.sp_tree = ttk.Treeview(table_frame, columns=("NIS", "Nama", "Kelas", "Total Poin", "Peringatan"),
                                show="headings", yscrollcommand=scroll_y.set)
        scroll_y.config(command=self.sp_tree.yview)
        
        columns = [("NIS", 100), ("Nama", 150), ("Kelas", 100), ("Total Poin", 100), ("Peringatan", 150)]
        for col, width in columns:
            self.sp_tree.heading(col, text=col)
            self.sp_tree.column(col, width=width)
        
        self.sp_tree.pack(fill="both", expand=True)
        
        # Tombol cetak
        tk.Button(self.content_area, text="Cetak Surat Peringatan", command=self.cetak_sp,
                bg="#2563eb", fg="white", font=("Segoe UI", 11, "bold"),
                relief="flat", padx=30, pady=10).pack(pady=20)
        
        self.refresh_sp_table()
    
    def refresh_sp_table(self):
        for item in self.sp_tree.get_children():
            self.sp_tree.delete(item)
        
        for siswa in db.get_siswa():
            total_poin = db.get_total_poin(siswa['nis'])
            if total_poin >= 50:
                peringatan = "SP 3 - Siap dikeluarkan"
            elif total_poin >= 35:
                peringatan = "SP 2 - Peringatan keras"
            elif total_poin >= 20:
                peringatan = "SP 1 - Peringatan ringan"
            else:
                peringatan = "-"
            
            self.sp_tree.insert("", "end", values=(siswa['nis'], siswa['nama'], siswa['kelas'], total_poin, peringatan))
    
    def cetak_sp(self):
        selection = self.sp_tree.selection()
        if not selection:
            messagebox.showwarning("Peringatan", "Pilih siswa untuk mencetak surat peringatan!")
            return
        
        values = self.sp_tree.item(selection[0])['values']
        if values[4] == "-":
            messagebox.showinfo("Info", f"Siswa {values[1]} belum memerlukan surat peringatan")
        else:
            messagebox.showinfo("Cetak Surat", f"Surat peringatan untuk {values[1]} ({values[4]}) berhasil dicetak!")
    
    def show_laporan(self):
        self.clear_content()
        
        header = tk.Frame(self.content_area, bg="white")
        header.pack(fill="x", padx=20, pady=20)
        tk.Label(header, text="Laporan Pelanggaran", font=("Segoe UI", 20, "bold"),
                bg="white", fg="#1e3a8a").pack(side="left", padx=20, pady=15)
        
        # Statistik
        stats_frame = tk.Frame(self.content_area, bg="#f3f4f6")
        stats_frame.pack(fill="x", padx=20, pady=20)
        
        # Hitung statistik
        total_siswa = len(db.get_siswa())
        total_pelanggaran = len(db.get_riwayat())
        
        if total_siswa > 0:
            rata_rata = total_pelanggaran / total_siswa
        else:
            rata_rata = 0
        
        stats = [
            ("Total Pelanggaran", total_pelanggaran),
            ("Total Siswa", total_siswa),
            ("Rata-rata per Siswa", f"{rata_rata:.2f}")
        ]
        
        for i, (label, value) in enumerate(stats):
            stat_card = tk.Frame(stats_frame, bg="white", relief="flat", bd=1)
            stat_card.grid(row=0, column=i, padx=10, pady=10, sticky="nsew")
            tk.Label(stat_card, text=label, font=("Segoe UI", 11),
                    bg="white", fg="#6b7280").pack(pady=(20, 5))
            tk.Label(stat_card, text=str(value), font=("Segoe UI", 28, "bold"),
                    bg="white", fg="#2563eb").pack(pady=(0, 20))
            stats_frame.grid_columnconfigure(i, weight=1)
        
        # Laporan detail
        laporan_frame = tk.Frame(self.content_area, bg="#f3f4f6")
        laporan_frame.pack(fill="both", expand=True, padx=20)
        
        tk.Label(laporan_frame, text="Detail Pelanggaran per Siswa", font=("Segoe UI", 14, "bold"),
                bg="#f3f4f6", fg="#1e3a8a").pack(anchor="w", pady=10)
        
        scroll_y = ttk.Scrollbar(laporan_frame)
        scroll_y.pack(side="right", fill="y")
        
        self.laporan_tree = ttk.Treeview(laporan_frame, columns=("NIS", "Nama", "Kelas", "Total Poin"),
                                        show="headings", yscrollcommand=scroll_y.set)
        scroll_y.config(command=self.laporan_tree.yview)
        
        self.laporan_tree.heading("NIS", text="NIS")
        self.laporan_tree.heading("Nama", text="Nama Siswa")
        self.laporan_tree.heading("Kelas", text="Kelas")
        self.laporan_tree.heading("Total Poin", text="Total Poin")
        
        self.laporan_tree.column("NIS", width=100)
        self.laporan_tree.column("Nama", width=200)
        self.laporan_tree.column("Kelas", width=100)
        self.laporan_tree.column("Total Poin", width=100)
        
        self.laporan_tree.pack(fill="both", expand=True)
        
        for siswa in db.get_siswa():
            total_poin = db.get_total_poin(siswa['nis'])
            self.laporan_tree.insert("", "end", values=(siswa['nis'], siswa['nama'], siswa['kelas'], total_poin))

# ==================== MAIN ====================
if __name__ == "__main__":
    app = Dashboard()
    app.mainloop()