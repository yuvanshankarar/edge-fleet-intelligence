import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="fleet_db",
    user="postgres",
    password="y7u9v2a5n"
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS appointments (

    id SERIAL PRIMARY KEY,

    plate_number VARCHAR(50),

    carrier VARCHAR(100),

    appointment_time TIMESTAMP,

    assigned_bay VARCHAR(50),

    status VARCHAR(50),

    site_id INTEGER,

    gate_id INTEGER
)
""")

conn.commit()

print("APPOINTMENTS TABLE CREATED")