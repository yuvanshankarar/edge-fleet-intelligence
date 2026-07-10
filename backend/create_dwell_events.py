import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="fleet_db",
    user="postgres",
    password="y7u9v2a5n"
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS dwell_events (

    id SERIAL PRIMARY KEY,

    plate_number VARCHAR(50),

    assigned_bay VARCHAR(50),

    entry_time TIMESTAMP,

    exit_time TIMESTAMP,

    duration_minutes INTEGER,

    status VARCHAR(50)
)
""")

conn.commit()

print("DWELL EVENTS TABLE CREATED")