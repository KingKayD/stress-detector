import streamlit as st
import joblib
import re

st.title("Mental Health Stress Detector")
st.write("Enter a piece of text below to assess whether it shows signs of stress.")

# Load saved model and vectorizer
model = joblib.load("stress_model.pkl")
vectorizer = joblib.load("stress_vectorizer.pkl")

st.header("Enter Text")

user_text = st.text_area(
    "Paste or type text here",
    height=200,
    placeholder="Type or paste a Reddit post, journal entry, or any text here..."
)

if st.button("Analyse"):
    if user_text.strip() == "":
        st.warning("Please enter some text before analysing.")
    else:
        # Clean the text the same way training data was cleaned
        clean = user_text.lower()
        clean = re.sub(r'[^a-z\s]', '', clean)
        clean = clean.strip()

        # Vectorize using the same vocabulary from training
        text_vectorized = vectorizer.transform([clean])

        # Predict
        prediction = model.predict(text_vectorized)[0]
        probability = model.predict_proba(text_vectorized)[0][1]

        if prediction == 1:
            st.error(f"Signs of stress detected — {probability*100:.1f}% probability")
        else:
            st.success(f"No significant stress detected — {probability*100:.1f}% probability")
            