from fastapi import FastAPI
from app.models import CustomerData
from app.rules import calculate_risk

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Churn Risk API"}

@app.post("/predict-risk")
def predict_risk(data: CustomerData):
    risk = calculate_risk(data)
    return {"risk": risk}