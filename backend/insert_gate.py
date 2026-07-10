import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="fleet_db",
    user="postgres",
    password="y7u9v2a5n"
)

cursor = conn.cursor()

cursor.execute("""
INSERT INTO gates
(
    site_id,
    gate_name,
    direction,
    camera_ip,
    status
)
VALUES
(
    1,
    'Gate A',
    'IN',
    '192.168.1.10',
    'ACTIVE'
)
""")

conn.commit()

print(
    "Gate inserted successfully"
)

conn.close()