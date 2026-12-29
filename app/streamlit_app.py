
import streamlit as st
import joblib

# Load saved model
saved_data = joblib.load("models/phishing_detector.pkl")

model = saved_data["model"]
tfidf = saved_data["tfidf"]

# Page configuration
st.set_page_config(
    page_title="Phishing Email Detector",
    page_icon="🔐",
    layout="centered"
)

# Custom styling
st.markdown("""
<style>
.main {
    padding-top: 2rem;
}
.result-box {
    padding: 20px;
    border-radius: 10px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("🔐 Phishing Email Detector")

st.write(
    "An ML-powered application that analyses email content "
    "and identifies potentially phishing emails."
)

st.divider()

# Input
email = st.text_area(
    "Enter email content",
    height=220,
    placeholder="Paste your email content here..."
)

# Buttons
col1, col2 = st.columns(2)

with col1:
    detect = st.button("🔍 Detect Email", use_container_width=True)

with col2:
    clear = st.button("🗑️ Clear", use_container_width=True)

if clear:
    st.rerun()

if detect:

    if not email.strip():
        st.warning("Please enter email content first.")

    else:
        # Convert email into numerical features
        email_features = tfidf.transform([email])

        # Predict
        prediction = model.predict(email_features)[0]
        probabilities = model.predict_proba(email_features)[0]

        # Display result
        st.divider()
        st.subheader("Detection Result")

        if prediction == "Phishing Email":
            st.error("⚠️ Potential Phishing Email Detected!")

        else:
            st.success("✅ Email Classified as Safe")

        # Display confidence
        confidence = max(probabilities) * 100

        st.write("Prediction confidence")
        st.progress(float(confidence / 100))
        st.write(f"{confidence:.2f}%")

        # Probability breakdown
        st.subheader("Prediction Breakdown")

        for label, probability in zip(model.classes_, probabilities):
            st.write(f"**{label}:** {probability * 100:.2f}%")

        st.caption(
            "This prediction is based on learned text patterns. "
            "It is not a guarantee that an email is safe or malicious."
        )
