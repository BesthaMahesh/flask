import pytest
from app import app

@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        yield client

# Test home route
def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Welcome" in response.data

# Test about route
def test_about(client):
    response = client.get("/about")
    assert response.status_code == 200
    assert b"About" in response.data

# Test dynamic route
def test_user(client):
    response = client.get("/user/Mahesh")
    assert response.status_code == 200
    assert b"Mahesh" in response.data

# Test API route
def test_api(client):
    response = client.get("/api/data")
    assert response.status_code == 200
    assert response.is_json

# Test POST request
def test_submit(client):
    response = client.post("/submit", data={"username": "Mahesh"})
    assert response.status_code == 200
    assert b"Mahesh" in response.data