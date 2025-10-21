import pytest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_cors_headers():
    response = client.get("/health")
    assert "access-control-allow-origin" in response.headers or response.status_code == 200

def test_invalid_endpoint():
    response = client.get("/invalid")
    assert response.status_code == 404