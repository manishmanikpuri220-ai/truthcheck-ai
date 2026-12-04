import streamlit as st
import joblib

# Load trained machine learning model
model = joblib.load("fake_news_model.pkl")

# Page configuration
st.set_page_config(
    page_title="TruthCheck AI",
    page_icon="📰",
    layout="centered"
)

# Custom styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101827, #172b46);
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
.stButton > button {
    background-color: #00c9a7;
    color: black;
    border-radius: 10px;
    font-weight: bold;
    width: 100%;
    padding: 12px;
}
.stTextArea textarea {
    background-color: #f5f7fa;
    color: #111827;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# Website heading
st.markdown(
    "<h1 style='text-align:center;'>📰 TruthCheck AI</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;'>Machine Learning-Based Fake News Detection</p>",
    unsafe_allow
