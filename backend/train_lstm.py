import pandas as pd
import numpy as np

from sklearn.preprocessing import MinMaxScaler

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
import joblib

df = pd.read_csv(
    "datasets/fleet_traffic.csv"
)

values = df[
    "vehicle_count"
].values.reshape(-1, 1)

scaler = MinMaxScaler()

scaled = scaler.fit_transform(
    values
)
joblib.dump(
    scaler,
    "fleet_scaler.pkl"
)


window = 20

X = []
y = []

for i in range(
    window,
    len(scaled)
):

    X.append(
        scaled[i-window:i]
    )

    y.append(
        scaled[i]
    )

X = np.array(X)
y = np.array(y)

print(
    "Training Samples:",
    len(X)
)

model = Sequential()

model.add(
    LSTM(
        64,
        return_sequences=True,
        input_shape=(window, 1)
    )
)

model.add(
    LSTM(32)
)

model.add(
    Dense(1)
)

model.compile(
    optimizer="adam",
    loss="mse"
)

model.fit(
    X,
    y,
    epochs=20,
    batch_size=32
)

model.save(
    "fleet_lstm_model.h5"
)

print(
    "Model Saved"
)