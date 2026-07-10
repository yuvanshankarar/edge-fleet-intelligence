import pandas as pd

from database import conn

query = """
SELECT
    timestamp,
    vehicle_count
FROM vehicle_logs
ORDER BY timestamp ASC
"""

df = pd.read_sql(
    query,
    conn
)

df.to_csv(
    "datasets/fleet_traffic.csv",
    index=False
)

print(
    f"Exported {len(df)} rows"
)