import streamlit as st
import random
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Hidden Device Detection System", layout="wide")

st.title("🔎 Hidden Device Detection System (Software Prototype)")
st.markdown("Simulated WiFi, BLE and RF Signal Analysis")

# -----------------------------
# 1. Simulate Device Signals
# -----------------------------
def generate_devices(n=10):
    devices = []
    for i in range(n):
        device = {
            "Device ID": f"Device_{i}",
            "RSSI": random.randint(-90, -30),
            "Known Device": random.choice([True, False]),
            "RF Spike Detected": random.choice([True, False]),
        }
        devices.append(device)
    return devices

# -----------------------------
# 2. Risk Score Calculation
# -----------------------------
def calculate_risk(device):
    risk = 0

    if not device["Known Device"]:
        risk += 3
    if device["RSSI"] > -50:
        risk += 2
    if device["RF Spike Detected"]:
        risk += 4

    return risk

# -----------------------------
# 3. Location Estimation
# -----------------------------
def estimate_location(rssi):
    if rssi > -50:
        return "Very Near"
    elif -70 <= rssi <= -50:
        return "Medium Distance"
    else:
        return "Far"

# -----------------------------
# 4. Generate Data
# -----------------------------
if st.button("Start Scanning"):
    devices = generate_devices(15)

    for device in devices:
        device["Risk Score"] = calculate_risk(device)
        device["Location"] = estimate_location(device["RSSI"])
        device["Suspicious"] = "YES" if device["Risk Score"] > 6 else "NO"

    df = pd.DataFrame(devices)

    st.subheader("📡 Detected Devices")
    st.dataframe(df)

    # -----------------------------
    # 5. Summary Metrics
    # -----------------------------
    total = len(df)
    suspicious = len(df[df["Suspicious"] == "YES"])

    col1, col2 = st.columns(2)
    col1.metric("Total Devices Detected", total)
    col2.metric("Suspicious Devices", suspicious)

    # -----------------------------
    # 6. Risk Score Chart
    # -----------------------------
    st.subheader("📊 Risk Score Analysis")

    plt.figure()
    plt.bar(df["Device ID"], df["Risk Score"])
    plt.xticks(rotation=45)
    plt.xlabel("Device ID")
    plt.ylabel("Risk Score")
    st.pyplot(plt)

    # -----------------------------
    # 7. Alert Section
    # -----------------------------
    if suspicious > 0:
        st.error("⚠️ Suspicious Device Detected!")
    else:
        st.success("✅ No High Risk Devices Found")

else:
    st.info("Click 'Start Scanning' to simulate device detection.")