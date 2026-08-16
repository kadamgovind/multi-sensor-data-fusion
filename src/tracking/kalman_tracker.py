import pandas as pd
import numpy as np
import os


# ==========================================
# CONFIGURATION
# ==========================================

INPUT_FILE = "data/processed/fused_sensor_data.csv"

OUTPUT_DIR = "data/processed"
OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "tracked_sensor_data.csv"
)


# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv(INPUT_FILE)

print("=" * 60)
print("KALMAN FILTER TARGET TRACKER")
print("=" * 60)

print(f"\nInput records: {len(df)}")


# ==========================================
# GPS → LOCAL X/Y COORDINATES
# ==========================================

EARTH_RADIUS = 6371000

base_lat = df["gps_latitude"].iloc[0]
base_lon = df["gps_longitude"].iloc[0]

lat_rad = np.radians(df["gps_latitude"])
lon_rad = np.radians(df["gps_longitude"])

base_lat_rad = np.radians(base_lat)
base_lon_rad = np.radians(base_lon)


# Convert latitude/longitude into meters
df["measured_y"] = (
    (lat_rad - base_lat_rad)
    * EARTH_RADIUS
)

df["measured_x"] = (
    (lon_rad - base_lon_rad)
    * EARTH_RADIUS
    * np.cos(base_lat_rad)
)


# ==========================================
# SIMPLE KALMAN FILTER
# ==========================================

# State:
# [x, y, vx, vy]

x = np.array([
    df["measured_x"].iloc[0],
    df["measured_y"].iloc[0],
    0.0,
    0.0
])


# State covariance
P = np.eye(4)


# Measurement noise
R = np.eye(2) * 4.0


# Process noise
Q = np.eye(4) * 0.01


# Measurement matrix
H = np.array([
    [1, 0, 0, 0],
    [0, 1, 0, 0]
])


# ==========================================
# STORAGE
# ==========================================

estimated_x = []
estimated_y = []

estimated_vx = []
estimated_vy = []


# ==========================================
# KALMAN FILTER LOOP
# ==========================================

previous_time = df["timestamp"].iloc[0]


for _, row in df.iterrows():

    current_time = row["timestamp"]

    dt = max(
        current_time - previous_time,
        1
    )

    previous_time = current_time


    # ------------------------------
    # State transition matrix
    # ------------------------------

    F = np.array([
        [1, 0, dt, 0],
        [0, 1, 0, dt],
        [0, 0, 1, 0],
        [0, 0, 0, 1]
    ])


    # ------------------------------
    # Prediction
    # ------------------------------

    x = F @ x

    P = (
        F @ P @ F.T
        + Q
    )


    # ------------------------------
    # Measurement
    # ------------------------------

    z = np.array([
        row["measured_x"],
        row["measured_y"]
    ])


    # ------------------------------
    # Kalman Update
    # ------------------------------

    innovation = (
        z - H @ x
    )

    S = (
        H @ P @ H.T
        + R
    )

    K = (
        P @ H.T
        @ np.linalg.inv(S)
    )

    x = (
        x +
        K @ innovation
    )

    P = (
        np.eye(4) -
        K @ H
    ) @ P


    # ------------------------------
    # Save estimate
    # ------------------------------

    estimated_x.append(x[0])
    estimated_y.append(x[1])

    estimated_vx.append(x[2])
    estimated_vy.append(x[3])


# ==========================================
# ADD TRACKING RESULTS
# ==========================================

df["estimated_x"] = estimated_x
df["estimated_y"] = estimated_y

df["estimated_velocity_x"] = estimated_vx
df["estimated_velocity_y"] = estimated_vy


df["estimated_speed"] = np.sqrt(
    df["estimated_velocity_x"] ** 2
    +
    df["estimated_velocity_y"] ** 2
)


# ==========================================
# SAVE
# ==========================================

os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)

df.to_csv(
    OUTPUT_FILE,
    index=False
)


# ==========================================
# RESULT
# ==========================================

print("\nKalman tracking completed successfully!")

print(
    f"Output saved to: {OUTPUT_FILE}"
)

print("\nTracking preview:")

print(
    df[
        [
            "timestamp",
            "measured_x",
            "measured_y",
            "estimated_x",
            "estimated_y",
            "estimated_speed",
            "fused_target"
        ]
    ].head(10)
)

print("\nAverage estimated speed:")

print(
    round(
        df["estimated_speed"].mean(),
        2
    ),
    "m/s"
)