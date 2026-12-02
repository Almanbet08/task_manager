import pytest
from fastapi.testclient import TestClient
from main import app


@pytest.fixture()
def client():
    return TestClient(app)

def test_register_success(client):
    response = client.post(
        "/auth/register",
        json={
            "email": "test@example.com",
            "password": "password123",
        }
    )
    assert response.status_code == 201

def test_register_invalid_email(client):
    response = client.post(
        "/auth/register",
        json={
            "email": "not_an_email",
            "password": "password123"
        }
    )
    assert response.status_code == 422

def test_register_short_password(client):
    response = client.post(
        "/auth/register",
        json={
            "email": "test@example.com",
            "password": "123",
        })
    assert response.status_code == 422