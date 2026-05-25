from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()

model = joblib.load("../model/fraud_model.pkl")
scaler = joblib.load("../model/scaler.pkl")


class Transaction(BaseModel):
    data: list


@app.get("/")
def home():
    return {"message": "Fraud Detection API Running"}


@app.post("/predict")
def predict(transaction: Transaction):

    data = np.array(transaction.data).reshape(1, -1)

    data = scaler.transform(data)

    prediction = model.predict(data)

    if prediction[0] == 1:
        return {"Fraud": "Yes"}
    else:
        return {"Fraud": "No"}