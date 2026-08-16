import subprocess
import sys


STEPS = [
    ("Sensor Simulation", "src/sensors/sensor_simulator.py"),
    ("Data Quality Check", "src/preprocessing/data_quality.py"),
    ("Data Preprocessing", "src/preprocessing/preprocess.py"),
    ("Sensor Fusion", "src/fusion/fusion_engine.py"),
    ("Kalman Tracking", "src/tracking/kalman_tracker.py"),
    ("Risk Analysis", "src/threat_analysis/risk_analyzer.py"),
]


def run_step(name, script):

    print("\n" + "=" * 60)
    print(f"RUNNING: {name}")
    print("=" * 60)

    result = subprocess.run(
        [sys.executable, script]
    )

    if result.returncode != 0:

        print(f"\n❌ {name} failed.")

        sys.exit(result.returncode)

    print(f"\n✅ {name} completed.")


def main():

    print("\n")
    print("=" * 60)
    print("MULTI-SENSOR DATA FUSION PIPELINE")
    print("=" * 60)

    for name, script in STEPS:
        run_step(name, script)

    print("\n" + "=" * 60)
    print("🎯 COMPLETE PIPELINE FINISHED SUCCESSFULLY")
    print("=" * 60)

    print("\nGenerated files:")

    print("✓ data/raw/sensor_data.csv")
    print("✓ data/processed/processed_sensor_data.csv")
    print("✓ data/processed/fused_sensor_data.csv")
    print("✓ data/processed/tracked_sensor_data.csv")
    print("✓ data/processed/final_sensor_analysis.csv")

    print("\nTo launch dashboard:")
    print("streamlit run dashboard/app.py")


if __name__ == "__main__":
    main()

    