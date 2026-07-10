from database import cursor

cursor.execute("""
INSERT INTO vehicle_registry
(
    plate_number,
    carrier,
    cargo_type,
    priority,
    status
)
VALUES

(
    'TN09AB1234',
    'DHL',
    'Engine Components',
    'HIGH',
    'APPROVED'
),

(
    'KA51XY9821',
    'Delhivery',
    'E-Commerce',
    'MEDIUM',
    'APPROVED'
),

(
    'MH04CD7788',
    'BlueDart',
    'Spare Parts',
    'HIGH',
    'APPROVED'
)

ON CONFLICT (plate_number)
DO NOTHING
""")

print("Sample Vehicles Added")