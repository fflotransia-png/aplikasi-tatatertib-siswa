import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_tatatertib"
)

cursor = db.cursor()


sql = """
INSERT INTO pelanggaran
(kode, nama_pelanggaran, poin)
VALUES (%s, %s, %s)
"""


data = (
    "P001",
    "Terlambat masuk sekolah",
    5
)


cursor.execute(sql, data)

db.commit()


print("Data pelanggaran berhasil ditambahkan")


cursor.close()
db.close()