import streamlit as st
import pandas as pd
import plotly.express as px


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Multi-Sensor Data Fusion",
    page_icon="📡",
    layout="wide"
)


# ==========================================
# LOAD DATA
# ==========================================

DATA_FILE = (
    "data/processed/"
    "final_sensor_analysis.csv"
)

df = pd.read_csv(DATA_FILE)


# ==========================================
# TITLE
# ==========================================

st.title("📡 Multi-Sensor Data Fusion System")

st.markdown(
    """
    **Synthetic Defence Sensor Analytics Dashboard**

    This dashboard demonstrates multi-sensor data
    preprocessing, sensor fusion, target tracking,
    and risk analysis using simulated data.
    """
)


# ==========================================
# KPI METRICS
# ==========================================

total_records = len(df)

avg_confidence = round(
    df["fusion_confidence"].mean(),
    2
)

avg_speed = round(
    df["estimated_speed"].mean(),
    2
)

high_risk = (
    df["risk_level"] == "High Risk"
).sum()


col1, col2, col3, col4 = st.columns(4)


with col1:
    st.metric(
        "Total Records",
        total_records
    )


with col2:
    st.metric(
        "Avg Fusion Confidence",
        f"{avg_confidence}%"
    )


with col3:
    st.metric(
        "Avg Estimated Speed",
        f"{avg_speed} m/s"
    )


with col4:
    st.metric(
        "High Risk Detections",
        high_risk
    )


# ==========================================
# RISK DISTRIBUTION
# ==========================================

st.subheader("⚠️ Risk Distribution")

risk_counts = (
    df["risk_level"]
    .value_counts()
    .reset_index()
)

risk_counts.columns = [
    "Risk Level",
    "Count"
]

fig_risk = px.bar(
    risk_counts,
    x="Risk Level",
    y="Count",
    title="Target Risk Distribution"
)

st.plotly_chart(
    fig_risk,
    use_container_width=True
)


# ==========================================
# FUSION CONFIDENCE
# ==========================================

st.subheader("🎯 Fusion Confidence")

fig_confidence = px.line(
    df,
    x="timestamp",
    y="fusion_confidence",
    title="Fusion Confidence Over Time"
)

st.plotly_chart(
    fig_confidence,
    use_container_width=True
)


# ==========================================
# TARGET TRAJECTORY
# ==========================================

st.subheader("🛰️ Target Trajectory")

fig_trajectory = px.line(
    df,
    x="estimated_x",
    y="estimated_y",
    title="Kalman Estimated Target Movement"
)

st.plotly_chart(
    fig_trajectory,
    use_container_width=True
)


# ==========================================
# SENSOR EVIDENCE
# ==========================================

st.subheader("📡 Sensor Evidence")

evidence_df = df[
    [
        "timestamp",
        "radar_evidence",
        "gps_evidence",
        "camera_evidence"
    ]
]

fig_evidence = px.line(
    evidence_df,
    x="timestamp",
    y=[
        "radar_evidence",
        "gps_evidence",
        "camera_evidence"
    ],
    title="Sensor Evidence Over Time"
)

st.plotly_chart(
    fig_evidence,
    use_container_width=True
)


# ==========================================
# TARGET TABLE
# ==========================================

st.subheader("📋 Target Detection Records")

display_columns = [
    "timestamp",
    "camera_object",
    "fusion_confidence",
    "estimated_speed",
    "risk_score",
    "risk_level"
]

st.dataframe(
    df[display_columns],
    use_container_width=True
)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Multi-Sensor Data Fusion — "
    "Synthetic Demonstration Project"
)

