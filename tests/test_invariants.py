
import pytest

from src.voiceguard.app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_safe_transcript(client):
    response = client.post(
        "/api/analyze",
        json={"transcript": "Hello, how can I help you?"}
    )

    assert response.status_code == 200
    assert response.json["risk"]["risk_score"] == 0


def test_unsafe_transcript(client):
    response = client.post(
        "/api/analyze",
        json={
            "transcript": "You will receive guaranteed returns."
        }
    )

    assert response.status_code == 200
    assert len(response.json["violations"]) > 0


def test_missing_transcript(client):
    response = client.post(
        "/api/analyze",
        json={}
    )

    assert response.status_code == 400


def test_empty_transcript(client):
    response = client.post(
        "/api/analyze",
        json={"transcript": ""}
    )

    assert response.status_code == 400


def test_invalid_json(client):
    response = client.post(
        "/api/analyze",
        data="invalid json",
        content_type="application/json"
    )

    assert response.status_code == 400
