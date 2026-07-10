from database import cursor

cursor.execute("""

SELECT table_name

FROM information_schema.tables

WHERE table_schema='public'

""")

print(cursor.fetchall())