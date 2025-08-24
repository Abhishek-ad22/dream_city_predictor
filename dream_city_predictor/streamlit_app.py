import streamlit as st
import pickle
import numpy as np

st.set_page_config(page_title="Dream City Predictor", page_icon="🏙️", layout="centered")
st.title("🏙️ Dream City Predictor")
st.caption("Move the sliders and click Predict!")

# Load artifacts
model = pickle.load(open("model.pkl", "rb"))
le_city = pickle.load(open("label_encoder.pkl", "rb"))

budget = st.slider("Budget Preference", 1, 10, 5)
tech = st.slider("Tech Affinity", 1, 10, 5)
social = st.slider("Social Life", 1, 10, 5)
nature = st.slider("Nature Love", 1, 10, 5)
workaholic = st.slider("Workaholic Level", 1, 10, 5)
food = st.slider("Food Preference", 1, 10, 5)
travel = st.slider("Travel Passion", 1, 10, 5)

if st.button("Predict Dream City"):
    arr = np.array([[budget, tech, social, nature, workaholic, food, travel]])
    pred = model.predict(arr)[0]
    city = le_city.inverse_transform([pred])[0]
    st.success(f"🌆 Your Dream City is: {city}")