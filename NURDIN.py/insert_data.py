import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_tatatertib"
)

cursor = db.cursor()


sql = """
INSERT INTO siswa 
(nis, nama, kelas, jk, alamat)
VALUES (%s, %s, %s, %s, %s)
"""

data = (
    "001",
    "Budi",
    "TI-1",
    "Laki-laki",
    "Banda Aceh"
)


cursor.execute(sql, data)

db.commit()

print("Data siswa berhasil ditambahkan")


cursor.close()
db.close()