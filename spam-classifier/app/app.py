""" import streamlit as st
import joblib

model = joblib.load("model/model.pkl")

st.title("📩 Email Spam Classifier")

user_input = st.text_area("Enter your message")

if st.button("Predict"):
    prediction = model.predict([user_input])

    if prediction[0] == 'spam':
        st.error("🚫 This is SPAM")
    else:
        st.success("✅ This is NOT Spam") """


import streamlit as st
import joblib

# Page config
st.set_page_config(
    page_title="Spam Detector",
    page_icon="📩",
    layout="centered"
)

# Load model
model = joblib.load("model/model.pkl")

# Custom CSS (UI styling)
st.markdown("""
    <style>
    .main {
        background-color: #0f172a;
        color: white;
    }
    .stTextArea textarea {
        border-radius: 10px;
        border: 2px solid #6366f1;
    }
    .stButton button {
        width: 100%;
        border-radius: 10px;
        background-color: #6366f1;
        color: white;
        font-size: 16px;
        height: 50px;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("<h1 style='text-align:center;'>📩 Spam Message Classifier</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Detect whether a message is Spam or Not</p>", unsafe_allow_html=True)

# Input box
user_input = st.text_area("✍️ Enter your message here", height=150)

# Predict button
if st.button("🔍 Analyze Message"):
    if user_input.strip() == "":
        st.warning("⚠️ Please enter a message")
    else:
        prediction = model.predict([user_input])

        st.markdown("---")

        if prediction[0] == 'spam':
            st.error("🚫 SPAM MESSAGE DETECTED")
            st.markdown("💡 This message looks suspicious. Avoid clicking links.")
        else:
            st.success("✅ SAFE MESSAGE")
            st.markdown("👍 This message appears legitimate.")

# Footer
st.markdown("---")
st.markdown("<p style='text-align:center;'>Built with ❤️ using Streamlit</p>", unsafe_allow_html=True)