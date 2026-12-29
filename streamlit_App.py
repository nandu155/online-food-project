import streamlit as st
import requests

st.title("Online Food Delivery Prediction")

Age = st.number_input("Age", value=25.0)
Gender = st.number_input("Gender", value=1.0)
Marital_Status = st.number_input("Marital Status", value=1.0)
Occupation = st.number_input("Occupation", value=2.0)
Monthly_Income = st.number_input("Monthly Income", value=3.0)
Educational_Qualifications = st.number_input("Educational Qualifications", value=3.0)
Family_size = st.number_input("Family size", value=4.0)
Customer_Type = st.number_input("Customer Type", value=1.0)
latitude = st.number_input("latitude", value=17.38)
longitude = st.number_input("longitude", value=78.48)
Pin_code = st.number_input("Pin code", value=500001.0)

if st.button("Predict"):
    data = {"Age": Age, "Gender": Gender, "Marital_Status": Marital_Status, "Occupation": Occupation, "Monthly_Income": Monthly_Income, "Educational_Qualifications": Educational_Qualifications, "Family_size": Family_size, "Customer_Type": Customer_Type, "latitude": latitude, "longitude": longitude, "Pin_code": Pin_code}
    response = requests.post("http://127.0.0.1:8000/predict", json=data)
    st.success(response.json()["result"])