import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="fleet_db",
    user="postgres",
    password="y7u9v2a5n"
)

cursor = conn.cursor()

cursor.execute("""
INSERT INTO appointments
(
    plate_number,
    carrier,
    appointment_time,
    assigned_bay,
    status,
    site_id,
    gate_id
)
VALUES
(
    'TN09AB1234',
    'DHL',
    NOW(),
    'Bay 1',
    'SCHEDULED',
    1,
    1
)
""")

conn.commit()

print("APPOINTMENT ADDED")