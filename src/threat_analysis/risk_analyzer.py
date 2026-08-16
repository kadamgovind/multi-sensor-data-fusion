import pandas as pd
import numpy as np
import os


# ==========================================
# CONFIGURATION
# ==========================================

INPUT_FILE = "data/processed/tracked_sensor_data.csv"

OUTPUT_DIR = "data/processed"

OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "final_sensor_analysis.csv"
)


# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv(INPUT_FILE)

print("=" * 60)
print("TARGET RISK ANALYSIS")
print("=" * 60)

print(f"\nInput records: {len(df)}")


# ==========================================
# SENSOR AGREEMENT
# ==========================================

sensor_values = df[
    [
        "radar_evidence",
        "gps_evidence",
        "camera_evidence"
    ]
]

df["sensor_agreement"] = (
    1 - sensor_values.std(axis=1)
)

df["sensor_agreement"] = np.clip(
    df["sensor_agreement"],
    0,
    1
)


# ==========================================
# RISK SCORE
# ==========================================

df["risk_score"] = (
    0.50 * df["fusion_score"]
    +
    0.30 * df["sensor_agreement"]
    +
    0.20 * df["camera_confidence"]
)

df["risk_score"] = (
    df["risk_score"] * 100
).round(2)


# ==========================================
# RISK CLASSIFICATION
# ==========================================

def classify_risk(score):

    if score >= 80:
        return "High Risk"

    elif score >= 60:
        return "Medium Risk"

    else:
        return "Low Risk"


df["risk_level"] = df["risk_score"].apply(
    classify_risk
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
# DISPLAY
# ==========================================

print("\nRisk analysis completed successfully!")

print(
    f"Output saved to: {OUTPUT_FILE}"
)

print("\nAnalysis preview:")

print(
    df[
        [
            "timestamp",
            "camera_object",
            "fusion_confidence",
            "sensor_agreement",
            "risk_score",
            "risk_level"
        ]
    ].head(10)
)

print("\nRisk Distribution:")

print(
    df["risk_level"].value_counts()
)

print("\nAverage Risk Score:")

print(
    round(
        df["risk_score"].mean(),
        2
    )
)