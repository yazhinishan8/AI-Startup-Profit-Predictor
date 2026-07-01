import streamlit as st
import pickle
import numpy as np

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Startup Profit Predictor",
    page_icon="🚀",
    layout="centered"
)

# ---------------- LOAD MODEL ----------------

model = pickle.load(open("MLR_model.pkl", "rb"))

# ---------------- CSS ----------------

st.markdown("""
<style>

.stApp{
background: linear-gradient(135deg,#0F172A,#1E3A8A,#2563EB);
}

.title{
text-align:center;
font-size:45px;
font-weight:bold;
color:white;
}

.sub{
text-align:center;
font-size:18px;
color:#E5E7EB;
margin-bottom:30px;
}

.block{
background:rgba(255,255,255,.15);
padding:25px;
border-radius:15px;
backdrop-filter: blur(10px);
}

.result{
background:#16A34A;
padding:20px;
border-radius:15px;
font-size:28px;
font-weight:bold;
color:white;
text-align:center;
}

.stButton>button{
width:100%;
background:#2563EB;
color:white;
height:50px;
font-size:18px;
border-radius:10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------

st.markdown("<div class='title'>🚀 AI Startup Profit Predictor</div>", unsafe_allow_html=True)

st.markdown("<div class='sub'>Predict Startup Profit using Multiple Linear Regression</div>", unsafe_allow_html=True)

st.markdown("<div class='block'>", unsafe_allow_html=True)

# ---------------- INPUTS ----------------

rd = st.number_input(
    "Research & Development Spend",
    min_value=0.0,
    value=100000.0
)

admin = st.number_input(
    "Administration Spend",
    min_value=0.0,
    value=100000.0
)

marketing = st.number_input(
    "Marketing Spend",
    min_value=0.0,
    value=100000.0
)

state = st.selectbox(
    "State",
    ["California", "Florida", "New York"]
)

# One-Hot Encoding

florida = 0
newyork = 0
california = 0

if state == "Florida":
    florida = 1
elif state == "New York":
    newyork = 1
else:
    california = 1

# ---------------- PREDICT ----------------

if st.button("🚀 Predict Profit"):

    features = np.array([[

        rd,
        admin,
        marketing,
        florida,
        newyork,
        california

    ]])

    prediction = model.predict(features)

    profit = float(prediction.flatten()[0])

    st.balloons()

    st.markdown(
        f"""
        <div class='result'>
        💰 Predicted Profit
        <br><br>
        ₹ {profit:,.2f}
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🤖 About")

st.sidebar.success("Multiple Linear Regression")

st.sidebar.write("""
### Features

✅ Predict Startup Profit

✅ 50 Startups Dataset

✅ Multiple Linear Regression

### Tech Stack

- Python
- Streamlit
- NumPy
- Scikit-Learn

""")