import mysql.connector
import hashlib


db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_tatatertib"
)

cursor = db.cursor()


username = input("Username : ")
password = input("Password : ")


hash_password = hashlib.sha256(
    password.encode()
).hexdigest()


sql = """
SELECT username, role
FROM users
WHERE username=%s
AND password_hash=%s
"""


data = (
    username,
    hash_password
)


cursor.execute(sql, data)


hasil = cursor.fetchone()


if hasil:
    print("======================")
    print("Login berhasil")
    print("Selamat datang", hasil[0])
    print("Role :", hasil[1])
    print("======================")

else:
    print("Username atau password salah")


cursor.close()
db.close()