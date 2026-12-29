import streamlit as st
import pickle

model = pickle.load(open("model.pkl", "rb"))

st.title("Online Food Order Prediction")

Age = st.number_input("Age", value=25)
Gender = st.number_input("Gender", value=1)
Marital_Status = st.number_input("Marital Status", value=1)
Occupation = st.number_input("Occupation", value=1)
Monthly_Income = st.number_input("Monthly Income", value=2)
Educational_Qualifications = st.number_input("Educational Qualifications", value=2)
Family_size = st.number_input("Family Size", value=3)
Customer_Type = st.number_input("Customer Type", value=1)
latitude = st.number_input("Latitude", value=12.97)
longitude = st.number_input("Longitude", value=77.59)
Pin_code = st.number_input("Pin Code", value=560001)

if st.button("Predict"):
    data = [[Age, Gender, Marital_Status, Occupation, Monthly_Income, Educational_Qualifications, Family_size, Customer_Type, latitude, longitude, Pin_code]]
    prediction = model.predict(data)
    if prediction[0] == 1:
        st.success("Will Order Food")
    else:
        st.error("Will Not Order Food")