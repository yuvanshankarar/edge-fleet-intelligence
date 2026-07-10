import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="fleet_db",
    user="postgres",
    password="y7u9v2a5n"
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS gates(

    id SERIAL PRIMARY KEY,

    site_id INTEGER
        REFERENCES sites(id),

    gate_name VARCHAR(100),

    direction VARCHAR(20),

    camera_ip VARCHAR(255),

    status VARCHAR(50)
)
""")

conn.commit()

print(
    "Gates table created successfully"
)

conn.close()