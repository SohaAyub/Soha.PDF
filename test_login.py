import sqlite3
from werkzeug.security import check_password_hash

email = input("Enter Email: ")
password = input("Enter Password: ")

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute(
    "SELECT password FROM users WHERE email=?",
    (email,)
)

user = cursor.fetchone()

conn.close()

if user:
    print("Password in database:")
    print(user[0])

    if check_password_hash(user[0], password):
        print("\n✅ LOGIN SUCCESS")
    else:
        print("\n❌ WRONG PASSWORD")
else:
    print("\n❌ USER NOT FOUND")