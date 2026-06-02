import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

# ----------------------------
# Page Config
# ----------------------------

st.set_page_config(
    page_title="Monsoon & Drought Analytics",
    page_icon="🌦",
    layout="wide"
)

# ----------------------------
# Load Data & Model
# ----------------------------

df = pd.read_csv("data/rainfall in india 1901-2015.csv")

model = joblib.load("models/drought_rf.pkl")

# ----------------------------
# Header
# ----------------------------

st.title("🌦 Monsoon & Drought Analytics Dashboard")

st.markdown("""
### Machine Learning Based Drought Risk Assessment

This project uses historical Indian rainfall data and
Machine Learning techniques to assess drought risk and
analyze long-term rainfall patterns.

#### Features

- Rainfall Trend Analysis
- State-wise Climate Analytics
- Drought Risk Prediction
- Feature Importance Analysis
- Interactive Dashboard
""")

# ----------------------------
# KPI CARDS
# ----------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Model", "Random Forest")

with col2:
    st.metric("Accuracy", "96.45%")

with col3:
    st.metric("Records", "4116")

with col4:
    st.metric("Years", "1901-2015")

st.divider()

# ----------------------------
# MAIN VISUALS
# ----------------------------

col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 India Rainfall Trend")
    st.image("outputs/rainfall_trend.png")

with col2:
    st.subheader("📊 Monthly Feature Importance")
    st.image("outputs/feature_importance.png")

st.divider()

# ----------------------------
# STATE ANALYSIS
# ----------------------------

st.header("📍 State-wise Rainfall Analysis")

selected_state = st.selectbox(
    "Select Subdivision",
    sorted(df["SUBDIVISION"].dropna().unique())
)

state_df = df[df["SUBDIVISION"] == selected_state]

st.write(
    f"Total Records Available: {len(state_df)}"
)

fig, ax = plt.subplots(figsize=(10,4))

ax.plot(
    state_df["YEAR"],
    state_df["ANNUAL"]
)

ax.set_title(
    f"{selected_state} Annual Rainfall Trend"
)

ax.set_xlabel("Year")
ax.set_ylabel("Annual Rainfall")

ax.grid(True)

st.pyplot(fig)

st.divider()

# ----------------------------
# DROUGHT PREDICTION
# ----------------------------

st.header("🌵 Drought Risk Prediction")

st.write(
    "Enter monthly rainfall values (mm) to estimate drought risk."
)

col1, col2, col3 = st.columns(3)

with col1:
    jan = st.number_input("January Rainfall (mm)", min_value=0.0)
    feb = st.number_input("February Rainfall (mm)", min_value=0.0)
    mar = st.number_input("March Rainfall (mm)", min_value=0.0)
    apr = st.number_input("April Rainfall (mm)", min_value=0.0)

with col2:
    may = st.number_input("May Rainfall (mm)", min_value=0.0)
    jun = st.number_input("June Rainfall (mm)", min_value=0.0)
    jul = st.number_input("July Rainfall (mm)", min_value=0.0)
    aug = st.number_input("August Rainfall (mm)", min_value=0.0)

with col3:
    sep = st.number_input("September Rainfall (mm)", min_value=0.0)
    octo = st.number_input("October Rainfall (mm)", min_value=0.0)
    nov = st.number_input("November Rainfall (mm)", min_value=0.0)
    dec = st.number_input("December Rainfall (mm)", min_value=0.0)

if st.button("🔍 Predict Drought Risk"):

    annual_rainfall = (
        jan + feb + mar + apr +
        may + jun + jul + aug +
        sep + octo + nov + dec
    )

    st.metric(
        "Estimated Annual Rainfall",
        f"{annual_rainfall:.2f} mm"
    )

    input_data = pd.DataFrame([[
        jan, feb, mar, apr,
        may, jun, jul, aug,
        sep, octo, nov, dec
    ]], columns=[
        "JAN","FEB","MAR","APR",
        "MAY","JUN","JUL","AUG",
        "SEP","OCT","NOV","DEC"
    ])

    prediction = model.predict(input_data)

    probability = model.predict_proba(input_data)

    drought_probability = probability[0][1] * 100

    st.info(
        f"Drought Probability: {drought_probability:.2f}%"
    )

    if prediction[0] == 1:
        st.error("⚠ High Drought Risk Detected")
    else:
        st.success("✅ No Significant Drought Risk")

st.divider()

# ----------------------------
# PROJECT INSIGHTS
# ----------------------------

st.header("📌 Key Insights")

st.success(
    "Monsoon months (June–September) contribute most strongly to drought prediction."
)

st.markdown("""
### Project Highlights

✅ Climate Analytics

✅ Drought Risk Assessment

✅ Random Forest Classification

✅ Rainfall Trend Analysis

✅ Feature Importance Visualization

✅ Interactive Streamlit Dashboard

✅ State-wise Climate Analysis
""")

st.divider()

st.caption(
    "Developed by Ayush Maurya | BS Applied AI & Data Science | IIT Jodhpur"
)