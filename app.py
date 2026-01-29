import streamlit as st
import requests
import time
import matplotlib.pyplot as plt

st.set_page_config(layout="wide")
st.title("📦 FastBox Logistics Simulator")

API_URL = "http://localhost:9000/run-simulation"

if st.button("▶ Run Simulation"):
    try:
        res = requests.post(API_URL, timeout=5)
        res.raise_for_status()
    except requests.exceptions.RequestException:
        st.error("❌ FastAPI backend not running.\nRun: uvicorn main:app")
        st.stop()

    data = res.json()

    st.subheader("🚚 Delivery Animation")
    anim = st.empty()

    for frame in data["frames"]:
        fig, ax = plt.subplots()

        for aid, agent in frame["agents"].items():
            ax.scatter(agent["pos"][0], agent["pos"][1])
            ax.text(agent["pos"][0], agent["pos"][1], aid)

        pkg = frame["package"]
        ax.scatter(pkg["dest"][0], pkg["dest"][1], marker="x")
        ax.text(pkg["dest"][0], pkg["dest"][1], pkg["id"])

        ax.set_xlim(0, 12)
        ax.set_ylim(0, 12)

        anim.pyplot(fig)
        time.sleep(0.8)

    st.subheader("📊 Report")
    st.json(data["agents"])
    st.success(
        f"🏆 Best Agent: {data['best_agent']['agent_id']} "
        f"(Distance: {data['best_agent']['total_distance']})"
    )
