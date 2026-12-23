
import streamlit as st
import pandas as pd
import pickle

# Load trained pipeline
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

st.set_page_config(
    page_title="Customer Purchase Prediction",
    page_icon="🛒"
)

st.title("🛒 Customer Purchase Prediction")
st.write("Predict whether an online visitor will purchase.")

st.header("Customer Information")

# Numerical features
Administrative = st.number_input("Administrative", min_value=0, value=1)
Administrative_Duration = st.number_input("Administrative Duration", min_value=0.0, value=30.0)

Informational = st.number_input("Informational", min_value=0, value=1)
Informational_Duration = st.number_input("Informational Duration", min_value=0.0, value=20.0)

ProductRelated = st.number_input("Product Related", min_value=0, value=10)
ProductRelated_Duration = st.number_input("Product Related Duration", min_value=0.0, value=300.0)

BounceRates = st.number_input("Bounce Rates", min_value=0.0, max_value=1.0, value=0.02)
ExitRates = st.number_input("Exit Rates", min_value=0.0, max_value=1.0, value=0.04)

PageValues = st.number_input("Page Values", min_value=0.0, value=5.0)
SpecialDay = st.number_input("Special Day", min_value=0.0, max_value=1.0, value=0.0)

OperatingSystems = st.number_input("Operating Systems", min_value=1, value=2)
Browser = st.number_input("Browser", min_value=1, value=2)
Region = st.number_input("Region", min_value=1, value=1)
TrafficType = st.number_input("Traffic Type", min_value=1, value=2)

# Categorical features
Month = st.selectbox(
    "Month",
    ["Feb", "Mar", "May", "June", "Jul",
     "Aug", "Sep", "Oct", "Nov", "Dec"]
)

VisitorType = st.selectbox(
    "Visitor Type",
    ["Returning_Visitor", "New_Visitor", "Other"]
)

Weekend = st.selectbox("Weekend", [False, True])

# Prediction
if st.button("Predict Purchase"):

    input_data = pd.DataFrame([{
        "Administrative": Administrative,
        "Administrative_Duration": Administrative_Duration,
        "Informational": Informational,
        "Informational_Duration": Informational_Duration,
        "ProductRelated": ProductRelated,
        "ProductRelated_Duration": ProductRelated_Duration,
        "BounceRates": BounceRates,
        "ExitRates": ExitRates,
        "PageValues": PageValues,
        "SpecialDay": SpecialDay,
        "OperatingSystems": OperatingSystems,
        "Browser": Browser,
        "Region": Region,
        "TrafficType": TrafficType,
        "Month": Month,
        "VisitorType": VisitorType,
        "Weekend": Weekend
    }])

    prediction = model.predict(input_data)[0]

    st.subheader("Prediction Result")

    if prediction:
        st.success("Customer is likely to purchase!")
    else:
        st.warning("Customer is unlikely to purchase!")

