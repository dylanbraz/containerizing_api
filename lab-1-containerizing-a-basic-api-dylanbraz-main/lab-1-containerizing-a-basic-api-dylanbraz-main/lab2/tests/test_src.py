from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_hello():
    response = client.get("/lab/hello")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}

def test_health():
    response = client.get("/lab/health")
    assert response.status_code == 200
    assert "time" in response.json()

def test_predict_valid():
    input_data = {
        "MedInc": 8.3252,
        "HouseAge": 41.0,
        "AveRooms": 6.984127,
        "AveBedrms": 1.023810,
        "Population": 322.0,
        "AveOccup": 2.555556,
        "Latitude": 37.88,
        "Longitude": -122.23
    }
    response = client.post("/lab/predict", json=input_data)
    assert response.status_code == 200
    assert "prediction" in response.json()

def test_predict_invalid_latitude():
    input_data = {
        "MedInc": 8.3252,
        "HouseAge": 41.0,
        "AveRooms": 6.984127,
        "AveBedrms": 1.023810,
        "Population": 322.0,
        "AveOccup": 2.555556,
        "Latitude": 91.0,
        "Longitude": -122.23
    }
    response = client.post("/lab/predict", json=input_data)
    assert response.status_code == 422

def test_predict_invalid_longitude():
    input_data = {
        "MedInc": 8.3252,
        "HouseAge": 41.0,
        "AveRooms": 6.984127,
        "AveBedrms": 1.023810,
        "Population": 322.0,
        "AveOccup": 2.555556,
        "Latitude": 37.88,
        "Longitude": -181.0
    }
    response = client.post("/lab/predict", json=input_data)
    assert response.status_code == 422