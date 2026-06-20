import mysql.connector


db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_tatatertib"
)

cursor = db.cursor()


sql = """
SELECT 
    siswa.nis,
    siswa.nama,
    siswa.kelas,
    riwayat_pelanggaran.nama_pelanggaran,
    riwayat_pelanggaran.poin,
    riwayat_pelanggaran.tanggal,
    riwayat_pelanggaran.keterangan

FROM siswa

JOIN riwayat_pelanggaran
ON siswa.nis = riwayat_pelanggaran.nis
"""


cursor.execute(sql)


data = cursor.fetchall()


print("===== LAPORAN TATA TERTIB =====")


for row in data:
    print("----------------------------")
    print("NIS          :", row[0])
    print("Nama         :", row[1])
    print("Kelas        :", row[2])
    print("Pelanggaran :", row[3])
    print("Poin         :", row[4])
    print("Tanggal      :", row[5])
    print("Keterangan   :", row[6])


cursor.close()
db.close()