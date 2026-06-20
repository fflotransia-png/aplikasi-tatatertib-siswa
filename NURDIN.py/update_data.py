import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_tatatertib"
)

cursor = db.cursor()


sql = """
UPDATE siswa
SET nama=%s, kelas=%s
WHERE nis=%s
"""

data = (
    "Ahmad",
    "TI-2",
    "001"
)


cursor.execute(sql, data)

db.commit()


print("Data berhasil diupdate")


cursor.close()
db.close()