import numpy as np
import pandas as pd
import os

# Number of readings
NUM_SAMPLES = 500

# Same results every time
np.random.seed(42)

# Timestamp
time = np.arange(NUM_SAMPLES)

# =========================
# RADAR SENSOR
# =========================

true_distance = 1000 + (time * 2)

radar_distance = (
    true_distance +
    np.random.normal(0, 15, NUM_SAMPLES)
)

radar_speed = (
    20 +
    np.random.normal(0, 1.5, NUM_SAMPLES)
)

radar_angle = (
    45 +
    np.random.normal(0, 2, NUM_SAMPLES)
)


# =========================
# GPS SENSOR
# =========================

base_latitude = 18.5204
base_longitude = 73.8567

gps_latitude = (
    base_latitude +
    (time * 0.00001) +
    np.random.normal(0, 0.00002, NUM_SAMPLES)
)

gps_longitude = (
    base_longitude +
    (time * 0.00001) +
    np.random.normal(0, 0.00002, NUM_SAMPLES)
)


# =========================
# CAMERA SENSOR
# =========================

objects = np.random.choice(
    ["Vehicle", "Person", "Unknown"],
    size=NUM_SAMPLES,
    p=[0.60, 0.25, 0.15]
)

camera_confidence = np.random.uniform(
    0.70,
    0.99,
    NUM_SAMPLES
)


# =========================
# CREATE DATAFRAME
# =========================

sensor_data = pd.DataFrame({

    "timestamp": time,

    "radar_distance_m": radar_distance,
    "radar_speed_mps": radar_speed,
    "radar_angle_deg": radar_angle,

    "gps_latitude": gps_latitude,
    "gps_longitude": gps_longitude,

    "camera_object": objects,
    "camera_confidence": camera_confidence
})


# =========================
# SAVE DATA
# =========================

output_directory = "data/raw"

os.makedirs(
    output_directory,
    exist_ok=True
)

output_file = os.path.join(
    output_directory,
    "sensor_data.csv"
)

sensor_data.to_csv(
    output_file,
    index=False
)


# =========================
# RESULT
# =========================

print("Sensor data generated successfully!")
print(f"Total samples: {len(sensor_data)}")
print(f"Saved to: {output_file}")

print("\nFirst 5 records:")
print(sensor_data.head())