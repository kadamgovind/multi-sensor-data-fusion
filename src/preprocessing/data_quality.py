import pandas as pd
import matplotlib.pyplot as plt


# Load sensor data
file_path = "data/raw/sensor_data.csv"

df = pd.read_csv(file_path)


# =========================
# BASIC INFORMATION
# =========================

print("=" * 50)
print("MULTI-SENSOR DATA QUALITY REPORT")
print("=" * 50)

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)


# =========================
# STATISTICS
# =========================

print("\nNumerical Statistics:")
print(df.describe())


# =========================
# RADAR VISUALIZATION
# =========================

plt.figure(figsize=(10, 5))

plt.plot(
    df["timestamp"],
    df["radar_distance_m"]
)

plt.title("Radar Distance Over Time")
plt.xlabel("Time")
plt.ylabel("Distance (meters)")

plt.grid(True)
plt.show()


# =========================
# GPS VISUALIZATION
# =========================

plt.figure(figsize=(8, 6))

plt.plot(
    df["gps_longitude"],
    df["gps_latitude"]
)

plt.title("GPS Target Movement")
plt.xlabel("Longitude")
plt.ylabel("Latitude")

plt.grid(True)
plt.show()


# =========================
# CAMERA CONFIDENCE
# =========================

plt.figure(figsize=(10, 5))

plt.plot(
    df["timestamp"],
    df["camera_confidence"]
)

plt.title("Camera Detection Confidence")
plt.xlabel("Time")
plt.ylabel("Confidence")

plt.grid(True)
plt.show()

print("\nData quality check completed successfully!")
