import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

# Test the /health endpoint
def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

# Test the /hello endpoint
def test_hello_endpoint_valid_input():
    response = client.get("/hello?name=John")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello John"}

# Test the /hello endpoint 400 response
def test_hello_endpoint_invalid_input():
    response = client.get("/hello")
    assert response.status_code == 422
    assert response.json() == {'detail': [{'input': None, 'loc': ['query', 'name'], 'msg': 'Field required', 'type': 'missing'}]}

# Test the /hello endpoint with values
@pytest.mark.parametrize("name, expected_message", [
    ("Alice", "Hello Alice"),
    ("Bob", "Hello Bob"),
    ("Charlie", "Hello Charlie"),
])
def test_hello_endpoint_various_values(name, expected_message):
    response = client.get(f"/hello?name={name}")
    assert response.status_code == 200
    assert response.json() == {"message": expected_message}
