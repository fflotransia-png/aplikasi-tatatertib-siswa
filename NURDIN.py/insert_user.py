import mysql.connector
import hashlib


db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_tatatertib"
)

cursor = db.cursor()


password = "admin123"

hash_password = hashlib.sha256(
    password.encode()
).hexdigest()


sql = """
INSERT INTO users
(username, password_hash, role)
VALUES (%s,%s,%s)
"""


data = (
    "admin",
    hash_password,
    "admin"
)


cursor.execute(sql, data)

db.commit()


print("User berhasil dibuat")


cursor.close()
db.close()