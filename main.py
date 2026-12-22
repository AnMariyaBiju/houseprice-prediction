import pickle
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel


# Initialize FastAPI app
app = FastAPI(title="California House Price Prediction API")


# Load the saved model and scaler
with open("best_housing_model.pkl", "rb") as f:
    model = pickle.load(f)


# Define input schema matching your form inputs
class HouseFeatures(BaseModel):
    longitude: float
    latitude: float
    housing_median_age: float
    total_rooms: float
    total_bedrooms: float
    population: float
    households: float
    median_income: float
    ocean_proximity: str  # "<1H OCEAN", "INLAND", "ISLAND", "NEAR BAY", "NEAR OCEAN"


@app.get("/")
def home():
    return {"message": "House Price Prediction API is running!"}


@app.post("/predict")
def predict_price(data: HouseFeatures):
    features = pd.DataFrame([data.model_dump()])
    prediction = model.predict(features)[0]


    return {
        "predicted_price": round(float(prediction), 2)
    }