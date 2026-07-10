from database import cursor

cursor.execute("SELECT NOW();")

print(cursor.fetchone())