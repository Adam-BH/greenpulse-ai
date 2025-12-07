from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
import os

app = FastAPI()

MODEL_PATH = "app/model/energy_model.pkl"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Model not found. Train the model first!")

model = joblib.load(MODEL_PATH)

# Request body structure
class PredictRequest(BaseModel):
    power_t: float
    power_t_1: float
    power_t_2: float
    hour: int
    day: int

@app.get("/")
def root():
    return {"status": "GreenPulse ML API running"}

@app.post("/predict")
def predict(data: PredictRequest):
    input_data = np.array([[  
        data.power_t,
        data.power_t_1,
        data.power_t_2,
        data.hour,
        data.day
    ]])

    prediction = model.predict(input_data)[0]
    return {"predicted_power": float(prediction)}
