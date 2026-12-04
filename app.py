import streamlit as st
import joblib

# Load trained model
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
    unsafe_allow_html=True
)

st.divider()

st.subheader("🔍 Check a News Article")

news = st.text_area(
    "Paste your news article below:",
    placeholder="Enter or paste a news article here...",
    height=220
)

if st.button("Analyze News"):

    if len(news.strip()) < 30:
        st.warning("Please enter a longer news article.")

    else:
        with st.spinner("Analyzing the article..."):

            prediction = model.predict([news])[0]
            probabilities = model.predict_proba([news])[0]

            scores = dict(zip(model.classes_, probabilities))
            confidence = float(scores[prediction]) * 100

        st.divider()

        if prediction == "REAL":
            st.success("✅ Prediction: REAL NEWS")
        else:
            st.error("⚠️ Prediction: FAKE NEWS")

        st.metric("Model Confidence", f"{confidence:.2f}%")
        st.progress(confidence / 100)

        st.info(
            "This result is based on patterns learned by a "
            "machine learning model. It does not independently "
            "verify whether the news is true."
        )

st.divider()

with st.expander("About TruthCheck AI"):
    st.write(
        "TruthCheck AI is an educational Artificial Intelligence "
        "and Machine Learning project. It uses TF-IDF vectorization "
        "and Logistic Regression to classify news articles as REAL or FAKE."
    )

st.caption(
    "Disclaimer: AI predictions are not proof of factual accuracy."
)
