from database import cursor, conn


def save_vehicle_log(
    vehicle_count,
    congestion,
    allocated_bay
):
    cursor.execute(
        """
        INSERT INTO vehicle_logs
        (
            vehicle_count,
            congestion,
            allocated_bay
        )
        VALUES (%s,%s,%s)
        """,
        (
            vehicle_count,
            congestion,
            allocated_bay
        )
    )

    conn.commit()


def get_vehicle_history():

    cur = conn.cursor()

    cur.execute("""
        SELECT timestamp, vehicle_count
        FROM vehicle_logs
        ORDER BY timestamp DESC
        LIMIT 20
    """)

    rows = cur.fetchall()

    cur.close()

    return rows