import streamlit as st
import pandas as pd
import pickle

# ----------------------------
# Load Model
# ----------------------------
pipe= pickle.load(open("pipe.pkl", "rb"))

# Load dataset
df = pd.read_csv("cleaned_data.csv")

st.set_page_config(page_title="Food Delivery Time Prediction", layout="wide")

st.title("🍔 Food Delivery Time Prediction App")

# ----------------------------
# Sidebar Inputs
# ----------------------------
st.sidebar.header("Enter Delivery Details")

distance = st.sidebar.number_input(
    "Distance (km)",
    min_value=0.5,
    max_value=20.0,
    value=5.0,
)

weather = st.sidebar.selectbox(
    "Weather",
    sorted(df["Weather"].unique())
)

traffic = st.sidebar.selectbox(
    "Traffic Level",
    sorted(df["Traffic_Level"].unique())
)

time_day = st.sidebar.selectbox(
    "Time of Day",
    sorted(df["Time_of_Day"].unique())
)

vehicle = st.sidebar.selectbox(
    "Vehicle Type",
    sorted(df["Vehicle_Type"].unique())
)

prep_time = st.sidebar.number_input(
    "Preparation Time (min)",
    min_value=5,
    max_value=30,
    value=10
)

experience = st.sidebar.selectbox(
    "Courier Experience (Years)",
    sorted(df["Courier_Experience_yrs"].unique())
)

# ----------------------------
# Prediction
# ----------------------------
if st.sidebar.button("Predict Delivery Time"):

    input_df = pd.DataFrame(
        {
            "Order_ID":[412],
            "Distance_km":[distance],
            "Weather":[weather],
            "Traffic_Level":[traffic],
            "Time_of_Day":[time_day],
            "Vehicle_Type":[vehicle],
            "Preparation_Time_min":[prep_time],
            "Courier_Experience_yrs":[experience]
        }
    )

    prediction = pipe.predict(input_df)

    st.subheader("You have selected:")

    st.write(f"**Distance:** {distance} km")
    st.write(f"**Weather:** {weather}")
    st.write(f"**Traffic Level:** {traffic}")
    st.write(f"**Time of Day:** {time_day}")
    st.write(f"**Vehicle Type:** {vehicle}")
    st.write(f"**Preparation Time:** {prep_time} min")
    st.write(f"**Courier Experience:** {experience} years")

    st.success(f"🚚 Predicted Delivery Time: {prediction[0]} minutes")
    