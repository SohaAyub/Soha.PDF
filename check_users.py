import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("SELECT id, name, email FROM users")

users = cursor.fetchall()

print("Users in database:")
print(users)

conn.close()