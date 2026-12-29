from fastapi import FastAPI
from pydantic import BaseModel
import pickle

app = FastAPI()
model = pickle.load(open("model.pkl", "rb"))

class FoodData(BaseModel):
    Age: float
    Gender: float
    Marital_Status: float
    Occupation: float
    Monthly_Income: float
    Educational_Qualifications: float
    Family_size: float
    Customer_Type: float
    latitude: float
    longitude: float
    Pin_code: float

@app.get("/")
def home():
    return {"message": "Online Food Prediction API"}

@app.post("/predict")
def predict(data: FoodData):
    values = [[data.Age, data.Gender, data.Marital_Status, data.Occupation, data.Monthly_Income, data.Educational_Qualifications, data.Family_size, data.Customer_Type, data.latitude, data.longitude, data.Pin_code]]
    pred = model.predict(values)[0]
    result = "Will Order Food" if pred == 1 else "Will Not Order Food"
    return {"prediction": int(pred), "result": result}