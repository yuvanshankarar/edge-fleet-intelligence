from database import conn, cursor

cursor.execute("""
INSERT INTO users(username,password)
VALUES(%s,%s)
""", ("admin","admin123"))

conn.commit()

print("User inserted!")