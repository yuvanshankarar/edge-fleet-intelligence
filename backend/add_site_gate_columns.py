import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="fleet_db",
    user="postgres",
    password="y7u9v2a5n"
)

cursor = conn.cursor()

try:

    cursor.execute("""
    ALTER TABLE gate_entry_log
    ADD COLUMN site_id INTEGER
    """)

except:
    pass

try:

    cursor.execute("""
    ALTER TABLE gate_entry_log
    ADD COLUMN gate_id INTEGER
    """)

except:
    pass

conn.commit()

print(
    "Columns added successfully"
)

conn.close()