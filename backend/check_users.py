from database import cursor

cursor.execute("SELECT * FROM users")

for row in cursor.fetchall():
    print(row)