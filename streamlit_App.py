import streamlit as st
import pickle

model = pickle.load(open("model.pkl", "rb"))

st.title("Online Food Order Prediction")

Age = st.number_input("Age")
Gender = st.number_input("Gender")
Marital_Status = st.number_input("Marital Status")
Occupation = st.number_input("Occupation")
Monthly_Income = st.number_input("Monthly Income")
Educational_Qualifications = st.number_input("Educational Qualifications")
Family_size = st.number_input("Family Size")
Customer_Type = st.number_input("Customer Type")
latitude = st.number_input("Latitude")
longitude = st.number_input("Longitude")
Pin_code = st.number_input("Pin Code")

if st.button("Predict"):
    values = [[Age, Gender, Marital_Status, Occupation, Monthly_Income, Educational_Qualifications, Family_size, Customer_Type, latitude, longitude, Pin_code]]
    pred = model.predict(values)[0]
    result = "Will Order Food" if pred == 1 else "Will Not Order Food"
    st.success(result)
