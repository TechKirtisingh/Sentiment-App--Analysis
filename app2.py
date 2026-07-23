import streamlit as st
import joblib

# -------------------- Background CSS --------------------
st.markdown("""
<style>

/* Background */
.stApp{
    background: linear-gradient(135deg,#E8F5E9,#FFFFFF);
}

/* All text */
html, body, [class*="css"]{
    color:black !important;
}

/* Labels */
label{
    color:black !important;
    font-weight:bold;
}

/* Text Area */
.stTextArea textarea{
    background-color:white !important;
    color:black !important;
    border:2px solid #4CAF50 !important;
    border-radius:10px !important;
    font-size:16px !important;
}

/* Placeholder text */
.stTextArea textarea::placeholder{
    color:#555 !important;
}

/* Button */
.stButton>button{
    background:#4CAF50;
    color:white;
    border:none;
    border-radius:10px;
    font-size:18px;
    font-weight:bold;
    width:100%;
}

.stButton>button:hover{
    background:#2E7D32;
    color:white;
}

/* Markdown text */
p, h1, h2, h3, h4, h5, h6{
    color:black !important;
}

</style>
""", unsafe_allow_html=True)

# -------------------- Load Model --------------------
model = joblib.load("model.pkl")
vectorizer = joblib.load("vect.pkl")

# -------------------- UI --------------------
st.title("😊 Sentiment Analysis App")

st.write("### Enter Any Sentence Below")

text = st.text_area("Enter Text")

if st.button("Predict"):

    text_vector = vectorizer.transform([text])

    prediction = model.predict(text_vector)

    if prediction[0] == "Positive":

        st.markdown("""
        <div style="
        background-color:#4CAF50;
        color:white;
        padding:18px;
        border-radius:12px;
        text-align:center;
        font-size:24px;
        font-weight:bold;">
        😊 Positive
        </div>
        """, unsafe_allow_html=True)

        st.balloons()

    elif prediction[0] == "Negative":

        st.markdown("""
        <div style="
        background-color:#F44336;
        color:white;
        padding:18px;
        border-radius:12px;
        text-align:center;
        font-size:24px;
        font-weight:bold;">
        ☹️ Negative
        </div>
        """, unsafe_allow_html=True)

        st.snow()

    else:

        st.markdown("""
        <div style="
        background-color:#2196F3;
        color:white;
        padding:18px;
        border-radius:12px;
        text-align:center;
        font-size:24px;
        font-weight:bold;">
        😐 Neutral
        </div>
        """, unsafe_allow_html=True)