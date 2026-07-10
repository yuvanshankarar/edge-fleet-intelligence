from database import cursor

cursor.execute("""
SELECT table_name
FROM information_schema.tables
WHERE table_schema='public'
""")

for row in cursor.fetchall():
    print(row)