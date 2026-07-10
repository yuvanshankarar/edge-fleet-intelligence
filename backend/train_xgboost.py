import pandas as pd
import joblib

from xgboost import XGBRegressor

df = pd.read_csv(
    "datasets/fleet_history.csv"
)

# create lag feature

df["prev_vehicle_count"] = (
    df["vehicle_count"].shift(1)
)

df = df.dropna()

X = df[
    ["prev_vehicle_count"]
]

y = df[
    "vehicle_count"
]

model = XGBRegressor(
    n_estimators=100,
    max_depth=3,
    learning_rate=0.1
)

model.fit(X, y)

joblib.dump(
    model,
    "models/fleet_forecast.pkl"
)

print("Model Saved Successfully")