import pandas as pd
import os
from sklearn.preprocessing import MinMaxScaler


# =========================
# LOAD RAW DATA
# =========================

input_file = "data/raw/sensor_data.csv"

df = pd.read_csv(input_file)

print("Raw data loaded successfully!")
print("Original shape:", df.shape)


# =========================
# REMOVE DUPLICATES
# =========================

df = df.drop_duplicates()

print("After removing duplicates:", df.shape)


# =========================
# HANDLE MISSING VALUES
# =========================

numeric_columns = [
    "radar_distance_m",
    "radar_speed_mps",
    "radar_angle_deg",
    "gps_latitude",
    "gps_longitude",
    "camera_confidence"
]

for column in numeric_columns:
    df[column] = df[column].fillna(
        df[column].median()
    )


# =========================
# NORMALIZATION
# =========================

scaler = MinMaxScaler()

df[
    [
        "radar_distance_normalized",
        "radar_speed_normalized",
        "radar_angle_normalized",
        "gps_latitude_normalized",
        "gps_longitude_normalized",
        "camera_confidence_normalized"
    ]
] = scaler.fit_transform(
    df[numeric_columns]
)


# =========================
# CREATE PROCESSED FOLDER
# =========================

output_directory = "data/processed"

os.makedirs(
    output_directory,
    exist_ok=True
)


# =========================
# SAVE PROCESSED DATA
# =========================

output_file = os.path.join(
    output_directory,
    "processed_sensor_data.csv"
)

df.to_csv(
    output_file,
    index=False
)


# =========================
# RESULT
# =========================

print("\nPreprocessing completed successfully!")

print("Processed shape:", df.shape)

print(
    f"Saved to: {output_file}"
)

print("\nProcessed data preview:")
print(df.head())
