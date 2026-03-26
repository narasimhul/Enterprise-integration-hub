import pytest
import json
from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


# --- Health Check ---

def test_health_check(client):
    res = client.get("/api/health")
    assert res.status_code == 200
    data = json.loads(res.data)
    assert data["status"] == "ok"


# --- /route endpoint ---

def test_route_missing_target(client):
    res = client.post("/api/route", json={})
    assert res.status_code == 400
    data = json.loads(res.data)
    assert "error" in data


def test_route_unknown_target(client):
    res = client.post("/api/route", json={"target": "unknown_api"})
    assert res.status_code == 200
    data = json.loads(res.data)
    assert "error" in data


# --- /aggregate endpoint ---

def test_aggregate_missing_targets(client):
    res = client.post("/api/aggregate", json={})
    assert res.status_code == 400
    data = json.loads(res.data)
    assert "error" in data


# --- /transform endpoint ---

def test_transform_missing_fields(client):
    res = client.post("/api/transform", json={"source_format": "weather_api"})
    assert res.status_code == 400


def test_transform_weather(client):
    payload = {
        "source_format": "weather_api",
        "data": {
            "city": "Bengaluru",
            "temperature_c": "27",
            "temperature_f": "80",
            "description": "Sunny",
            "humidity": "60",
            "wind_speed_kmph": "15",
        }
    }
    res = client.post("/api/transform", json=payload)
    assert res.status_code == 200
    data = json.loads(res.data)
    assert data["transformed"]["type"] == "weather"
    assert data["transformed"]["location"] == "Bengaluru"


def test_transform_jokes(client):
    payload = {
        "source_format": "jokes_api",
        "data": {
            "type": "general",
            "setup": "Why did the developer quit?",
            "punchline": "Because they didn't get arrays.",
        }
    }
    res = client.post("/api/transform", json=payload)
    assert res.status_code == 200
    data = json.loads(res.data)
    assert data["transformed"]["type"] == "joke"


def test_transform_unsupported_format(client):
    payload = {"source_format": "unknown_format", "data": {}}
    res = client.post("/api/transform", json=payload)
    assert res.status_code == 200
    data = json.loads(res.data)
    assert "error" in data["transformed"]
