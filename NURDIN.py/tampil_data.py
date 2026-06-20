import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_tatatertib"
)

cursor = db.cursor()


cursor.execute("SELECT * FROM siswa")

hasil = cursor.fetchall()


for data in hasil:
    print(data)


cursor.close()
db.close()