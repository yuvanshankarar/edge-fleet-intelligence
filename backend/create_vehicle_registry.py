from database import cursor

cursor.execute("""
CREATE TABLE IF NOT EXISTS vehicle_registry (

    id SERIAL PRIMARY KEY,

    plate_number VARCHAR(20) UNIQUE,

    carrier VARCHAR(100),

    cargo_type VARCHAR(100),

    priority VARCHAR(20),

    status VARCHAR(20)
)
""")

print("Vehicle Registry Table Created")