from pydantic import BaseModel, field_validator
from typing import List

class HousingInput(BaseModel):
    MedInc: float
    HouseAge: float
    AveRooms: float
    AveBedrms: float
    Population: float
    AveOccup: float
    Latitude: float
    Longitude: float

    @field_validator('Latitude')
    def validate_latitude(cls, v):
        if not -90 <= v <= 90:
            raise ValueError("Value error, Invalid value for Latitude")
        return v

    @field_validator('Longitude')
    def validate_longitude(cls, v):
        if not -180 <= v <= 180:
            raise ValueError("Value error, Invalid value for Longitude")
        return v

class HousingOutput(BaseModel):
    prediction: float

from fastapi import FastAPI, HTTPException
from datetime import datetime
import joblib
from .models import HousingInput, HousingOutput

housing_app = FastAPI()

model = joblib.load("model_pipeline.pkl")

@housing_app.get("/hello")
def hello():
    return {"message": "Hello World"}

@housing_app.get("/health")
def health():
    return {"time": datetime.now().isoformat()}

@housing_app.post("/predict", response_model=HousingOutput)
def predict(input_data: HousingInput):
    try:
        features = [
            input_data.MedInc, input_data.HouseAge, input_data.AveRooms,
            input_data.AveBedrms, input_data.Population, input_data.AveOccup,
            input_data.Latitude, input_data.Longitude
        ]
        prediction = model.predict([features])[0]
        return HousingOutput(prediction=prediction)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))