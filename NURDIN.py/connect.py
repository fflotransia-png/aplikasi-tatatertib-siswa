import mysql.connector

# koneksi ke database
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_tatatertib"
)

cursor = db.cursor()

# TABEL SISWA
cursor.execute("""
CREATE TABLE IF NOT EXISTS siswa (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nis VARCHAR(20) UNIQUE NOT NULL,
    nama VARCHAR(100) NOT NULL,
    kelas VARCHAR(10) NOT NULL,
    jk ENUM('Laki-laki','Perempuan') NOT NULL,
    alamat TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# TABEL PELANGGARAN
cursor.execute("""
CREATE TABLE IF NOT EXISTS pelanggaran (
    id INT AUTO_INCREMENT PRIMARY KEY,
    kode VARCHAR(10) UNIQUE NOT NULL,
    nama_pelanggaran VARCHAR(200) NOT NULL,
    poin INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# TABEL RIWAYAT PELANGGARAN
cursor.execute("""
CREATE TABLE IF NOT EXISTS riwayat_pelanggaran (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nis VARCHAR(20) NOT NULL,
    kode_pelanggaran VARCHAR(10) NOT NULL,
    nama_pelanggaran VARCHAR(200) NOT NULL,
    poin INT NOT NULL,
    tanggal DATE NOT NULL,
    keterangan TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (nis) REFERENCES siswa(nis)
    ON DELETE CASCADE,

    FOREIGN KEY (kode_pelanggaran) REFERENCES pelanggaran(kode)
    ON DELETE CASCADE
)
""")

# TABEL USERS
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('admin','guru') DEFAULT 'guru',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# simpan perubahan
db.commit()

# cek koneksi
if db.is_connected():
    print("Koneksi database berhasil")
    print("Semua tabel berhasil dibuat")


# tutup koneksi
cursor.close()
db.close()