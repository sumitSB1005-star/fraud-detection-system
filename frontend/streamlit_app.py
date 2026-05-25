import streamlit as st
import requests

# Page config
st.set_page_config(page_title="Bank Fraud Detection", layout="wide")

# Custom CSS
st.markdown(
    """
    <style>
    .stApp {
        background-image: url('https://images.unsplash.com/photo-1554224155-6726b3ff858f');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }

    .main-box {
        background: rgba(0,0,0,0.7);
        padding: 30px;
        border-radius: 20px;
        margin-top: 50px;
    }

    h1 {
        color: white;
        text-align: center;
        font-size: 50px;
    }

    p {
        color: white;
        text-align: center;
        font-size: 20px;
    }

    .stTextInput > div > div > input {
        background-color: white;
        color: black;
        border-radius: 10px;
    }

    .stButton button {
        width: 100%;
        background-color: #00c853;
        color: white;
        height: 50px;
        border-radius: 10px;
        font-size: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Main UI
st.markdown('<div class="main-box">', unsafe_allow_html=True)

st.title("🏦 Bank Fraud Detection System")
st.write("AI Powered Fraud Detection Using Machine Learning")

values = st.text_input(
    "Enter Amount, Device Risk, IP Risk",
    placeholder="Example: 1000,9,8"
)

if st.button("Predict Fraud"):

    try:
        data = [float(x) for x in values.split(",")]

        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json={"data": data}
        )

        result = response.json()

        if result["Fraud"] == "Yes":
            st.error("⚠ Fraud Transaction Detected")
        else:
            st.success("✅ Safe Transaction")

    except:
        st.warning("Please enter valid input values")

st.markdown('</div>', unsafe_allow_html=True)