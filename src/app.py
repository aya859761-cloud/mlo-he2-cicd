from fastapi import FastAPI
from src.model import predict

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/predict")
def run_prediction(payload: dict):
    return predict(payload)