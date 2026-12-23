from fastapi.testclient import TestClient
from main import app
#main
client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "House Price Prediction API is running!"
    }


def test_prediction():
    payload = {
        "longitude": -118.25,
        "latitude": 34.05,
        "housing_median_age": 25.0,
        "total_rooms": 1500.0,
        "total_bedrooms": 300.0,
        "population": 1000.0,
        "households": 350.0,
        "median_income": 4.5,
        "ocean_proximity": "INLAND"
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    result = response.json()

    assert "predicted_price" in result
    assert isinstance(result["predicted_price"], (int, float))


def test_invalid_prediction():
    response = client.post(
        "/predict",
        json={"median_income": 4.5}
    )

    assert response.status_code == 422
