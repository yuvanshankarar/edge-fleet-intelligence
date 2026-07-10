import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="fleet_db",
    user="postgres",
    password="y7u9v2a5n"
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sites(

    id SERIAL PRIMARY KEY,

    site_name VARCHAR(100) NOT NULL,

    location VARCHAR(200),

    timezone VARCHAR(50),

    capacity INTEGER
)
""")

conn.commit()

print(
    "Sites table created successfully"
)

conn.close()