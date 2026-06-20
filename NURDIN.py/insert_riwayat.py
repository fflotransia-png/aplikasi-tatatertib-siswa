import mysql.connector
from datetime import date


db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_tatatertib"
)

cursor = db.cursor()


sql = """
INSERT INTO riwayat_pelanggaran
(
    nis,
    kode_pelanggaran,
    nama_pelanggaran,
    poin,
    tanggal,
    keterangan
)
VALUES (%s,%s,%s,%s,%s,%s)
"""


data = (
    "001",
    "P001",
    "Terlambat masuk sekolah",
    5,
    date.today(),
    "Datang terlambat 15 menit"
)


cursor.execute(sql, data)

db.commit()


print("Riwayat pelanggaran berhasil ditambahkan")


cursor.close()
db.close()