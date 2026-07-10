import pandas as pd
import numpy as np
import joblib

from tensorflow.keras.models import load_model

model = load_model(
    "fleet_lstm_model.h5",
    compile=False
)

scaler = joblib.load(
    "fleet_scaler.pkl"
)


def predict_traffic():

    df = pd.read_csv(
        "datasets/fleet_traffic.csv"
    )

    values = df[
        "vehicle_count"
    ].to_numpy(dtype=np.float64).reshape(-1, 1)

    scaled = scaler.transform(
        values
    )

    window = 20

    last_window = scaled[-window:]

    X = np.array(
        [last_window]
    )

    prediction = model.predict(
        X,
        verbose=0
    )

    predicted = scaler.inverse_transform(
        prediction
    )

    return int(
        predicted[0][0]
    )