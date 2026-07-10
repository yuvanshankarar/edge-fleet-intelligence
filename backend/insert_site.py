import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="fleet_db",
    user="postgres",
    password="y7u9v2a5n"
)

cursor = conn.cursor()

cursor.execute("""
INSERT INTO sites
(
    site_name,
    location,
    timezone,
    capacity
)
VALUES
(
    'Hosur Distribution Center',
    'Hosur, Tamil Nadu',
    'Asia/Kolkata',
    100
)
""")

conn.commit()

print("Site inserted successfully")

conn.close()