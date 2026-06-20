import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_tatatertib"
)

cursor = db.cursor()


sql = """
DELETE FROM siswa
WHERE nis=%s
"""

data = ("001",)


cursor.execute(sql, data)

db.commit()


print("Data berhasil dihapus")


cursor.close()
db.close()