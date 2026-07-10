from database import conn, cursor

cursor.execute("DELETE FROM users")

conn.commit()

print("All users deleted")