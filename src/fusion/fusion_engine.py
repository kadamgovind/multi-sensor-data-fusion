import pandas as pd
import numpy as np
import os


# ==========================================
# CONFIGURATION
# ==========================================

INPUT_FILE = "data/processed/processed_sensor_data.csv"
OUTPUT_DIR = "data/processed"
OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "fused_sensor_data.csv"
)


# Sensor weights
RADAR_WEIGHT = 0.40
GPS_WEIGHT = 0.35
CAMERA_WEIGHT = 0.25


# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv(INPUT_FILE)

print("=" * 60)
print("MULTI-SENSOR DATA FUSION ENGINE")
print("=" * 60)

print(f"\nInput records: {len(df)}")


# ==========================================
# RADAR EVIDENCE
# ==========================================

# Radar evidence is based on the stability
# of the measured target parameters.

radar_evidence = (
    1 -
    (
        abs(df["radar_distance_normalized"] - 0.5) * 0.5
    )
)

radar_evidence = np.clip(
    radar_evidence,
    0,
    1
)


# ==========================================
# GPS EVIDENCE
# ==========================================

# GPS evidence considers the continuity
# of the target's geographic movement.

gps_lat_change = (
    df["gps_latitude_normalized"]
    .diff()
    .abs()
    .fillna(0)
)

gps_lon_change = (
    df["gps_longitude_normalized"]
    .diff()
    .abs()
    .fillna(0)
)

gps_movement = (
    gps_lat_change +
    gps_lon_change
)

gps_evidence = 1 - np.clip(
    gps_movement * 20,
    0,
    1
)


# ==========================================
# CAMERA EVIDENCE
# ==========================================

camera_evidence = (
    df["camera_confidence_normalized"]
)


# ==========================================
# FUSION SCORE
# ==========================================

df["radar_evidence"] = radar_evidence
df["gps_evidence"] = gps_evidence
df["camera_evidence"] = camera_evidence


df["fusion_score"] = (
    RADAR_WEIGHT * df["radar_evidence"]
    +
    GPS_WEIGHT * df["gps_evidence"]
    +
    CAMERA_WEIGHT * df["camera_evidence"]
)


# ==========================================
# FUSION CONFIDENCE
# ==========================================

df["fusion_confidence"] = (
    df["fusion_score"] * 100
).round(2)


# ==========================================
# TARGET CLASSIFICATION
# ==========================================

def classify_target(row):

    camera_object = row["camera_object"]
    confidence = row["fusion_confidence"]

    if confidence >= 80:

        if camera_object == "Vehicle":
            return "High-Confidence Vehicle"

        elif camera_object == "Person":
            return "High-Confidence Person"

        else:
            return "High-Confidence Unknown"

    elif confidence >= 60:

        return f"Probable {camera_object}"

    else:

        return "Low-Confidence Detection"


df["fused_target"] = df.apply(
    classify_target,
    axis=1
)


# ==========================================
# SAVE RESULT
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
# DISPLAY RESULT
# ==========================================

print("\nFusion completed successfully!")

print(
    f"Output saved to: {OUTPUT_FILE}"
)

print("\nFusion results:")

print(
    df[
        [
            "timestamp",
            "camera_object",
            "radar_evidence",
            "gps_evidence",
            "camera_evidence",
            "fusion_confidence",
            "fused_target"
        ]
    ].head(10)
)

print("\nAverage Fusion Confidence:")

print(
    round(
        df["fusion_confidence"].mean(),
        2
    ),
    "%"
)

print("\nTarget Distribution:")

print(
    df["fused_target"].value_counts()
)