import os
import joblib
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.ensemble import RandomForestClassifier

st.set_page_config(page_title="AgroDoom AI - Smart Crop Recommender", page_icon="🌱", layout="wide")

# Load trained model (auto-trains if crop_model.pkl is missing)
@st.cache_resource
def load_model():
    model_path = "crop_model.pkl"
    if not os.path.exists(model_path):
        df = pd.read_csv("Crop_recommendation.csv")
        X = df[["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]]
        y = df["label"]
        clf = RandomForestClassifier(n_estimators=100, random_state=42)
        clf.fit(X, y)
        joblib.dump(clf, model_path)
        return clf
    return joblib.load(model_path)

model = load_model()

# Preset soil profiles for fast testing & demos
PRESETS = {
    "Custom Input": {"N": 90, "P": 42, "K": 43, "temp": 21.0, "hum": 82.0, "ph": 6.5, "rain": 202.0},
    "West Bengal Alluvial (Rice/Jute)": {"N": 85, "P": 45, "K": 40, "temp": 25.0, "hum": 83.0, "ph": 6.4, "rain": 220.0},
    "Dry Sandy Soil (Chickpea/Lentil)": {"N": 35, "P": 65, "K": 80, "temp": 19.0, "hum": 18.0, "ph": 7.2, "rain": 75.0},
    "High-Rainfall Hill (Coffee/Apple)": {"N": 100, "P": 25, "K": 30, "temp": 25.0, "hum": 58.0, "ph": 6.8, "rain": 165.0},
}

# Header
st.title("🌱 AgroDoom AI: Smart Crop Recommendation System")
st.caption("Team DOOMVERSE | GDG On Campus NSEC — DOOMSNIGHT ML Sprint 2026")
st.markdown("Enter your soil nutrients and local weather conditions to get **Top-3 AI crop recommendations** and **soil health advice**.")

# Sidebar Presets
st.sidebar.header("⚡ Quick Test Presets")
preset_choice = st.sidebar.selectbox("Choose a sample soil profile:", list(PRESETS.keys()))
p = PRESETS[preset_choice]

st.sidebar.markdown("---")
st.sidebar.info(
    "**How it works:** Uses a Random Forest classifier trained on 2,200 real Indian agricultural samples across 22 crops."
)

# Input Sliders
col1, col2 = st.columns(2)

with col1:
    st.subheader("🧪 Soil Nutrients & pH")
    N = st.slider("Nitrogen (N) [kg/ha]", 0, 140, int(p["N"]))
    P = st.slider("Phosphorus (P) [kg/ha]", 5, 145, int(p["P"]))
    K = st.slider("Potassium (K) [kg/ha]", 5, 205, int(p["K"]))
    ph = st.slider("Soil pH", 3.5, 9.5, float(p["ph"]), step=0.1)

with col2:
    st.subheader("🌦️ Climate & Weather")
    temperature = st.slider("Temperature (°C)", 8.0, 45.0, float(p["temp"]), step=0.5)
    humidity = st.slider("Relative Humidity (%)", 10.0, 100.0, float(p["hum"]), step=1.0)
    rainfall = st.slider("Rainfall (mm)", 20.0, 300.0, float(p["rain"]), step=5.0)

st.markdown("---")

# Predict Button
if st.button("🔍 Recommend Best Crops", type="primary", use_container_width=True):
    input_df = pd.DataFrame(
        [[N, P, K, temperature, humidity, ph, rainfall]],
        columns=["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
    )

    probs = model.predict_proba(input_df)[0]
    classes = model.classes_
    top3_idx = np.argsort(probs)[::-1][:3]

    best_crop = classes[top3_idx[0]].capitalize()
    best_conf = probs[top3_idx[0]] * 100

    st.success(f"### 🏆 Top Recommended Crop: **{best_crop}** ({best_conf:.1f}% confidence)")

    # Show Top-3 Breakdown
    st.subheader("📊 Top 3 Suitable Crops")
    c1, c2, c3 = st.columns(3)
    for col, idx, rank in zip([c1, c2, c3], top3_idx, ["🥇 1st Choice", "🥈 2nd Choice", "🥉 3rd Choice"]):
        crop_name = classes[idx].capitalize()
        confidence = probs[idx] * 100
        col.metric(label=rank, value=crop_name, delta=f"{confidence:.1f}% match")

    # Soil Health Advisor
    st.subheader("🩺 Automated Soil Health Tips")
    tips = []
    if ph < 5.5:
        tips.append("Soil is **too acidic** (pH < 5.5). Consider adding agricultural lime to balance pH.")
    elif ph > 7.5:
        tips.append("Soil is **alkaline** (pH > 7.5). Consider adding organic compost or gypsum.")
    else:
        tips.append("Soil pH is in the **ideal neutral range** (5.5 – 7.5) for most crops.")

    if N < 40:
        tips.append("**Low Nitrogen:** Add urea, compost, or plant nitrogen-fixing legumes.")
    if P < 30:
        tips.append("**Low Phosphorus:** Consider bone meal or single superphosphate (SSP).")
    if K < 30:
        tips.append("**Low Potassium:** Apply potash fertilizer or wood ash.")

    for tip in tips:
        st.write(f"- {tip}")