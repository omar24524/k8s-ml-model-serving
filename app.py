import os
import socket
import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

bundle = joblib.load("model.pkl")
app = FastAPI(title="Iris classifier")

class Flower(BaseModel):
    features: list[float] = Field(min_length=4, max_length=4)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(flower: Flower):
    index = bundle["model"].predict([flower.features])[0]
    return {
        "prediction": bundle["labels"][index],
        "model_version": os.getenv("MODEL_VERSION", "dev"),
        "pod": socket.gethostname(),
    }
