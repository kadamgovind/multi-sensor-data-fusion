import pandas as pd
import matplotlib.pyplot as plt


# ==========================================
# LOAD TRACKED DATA
# ==========================================

file_path = "data/processed/tracked_sensor_data.csv"

df = pd.read_csv(file_path)


# ==========================================
# TARGET TRAJECTORY
# ==========================================

plt.figure(figsize=(10, 7))

plt.plot(
    df["measured_x"],
    df["measured_y"],
    label="Measured Position",
    alpha=0.6
)

plt.plot(
    df["estimated_x"],
    df["estimated_y"],
    label="Kalman Estimated Position",
    linewidth=2
)

plt.scatter(
    df["estimated_x"].iloc[0],
    df["estimated_y"].iloc[0],
    label="Start"
)

plt.scatter(
    df["estimated_x"].iloc[-1],
    df["estimated_y"].iloc[-1],
    label="End"
)

plt.title(
    "Multi-Sensor Target Tracking"
)

plt.xlabel("X Position (meters)")
plt.ylabel("Y Position (meters)")

plt.legend()
plt.grid(True)

plt.show()


# ==========================================
# ESTIMATED SPEED
# ==========================================

plt.figure(figsize=(10, 5))

plt.plot(
    df["timestamp"],
    df["estimated_speed"]
)

plt.title(
    "Estimated Target Speed"
)

plt.xlabel("Time")
plt.ylabel("Speed (m/s)")

plt.grid(True)

plt.show()


print("Tracking visualization completed successfully!")