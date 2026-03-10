import pytest
from fastapi.testclient import TestClient
from main import app
from unittest.mock import patch

client = TestClient(app)

def test_guideline_endpoint_missing_body():
    response = client.post("/guideline")
    assert response.status_code == 422

@patch("main.get_cached_guideline")
def test_guideline_endpoint_cached(mock_get_cache):
    mock_get_cache.return_value = "This is a cached guideline."

    payload = {
        "user_id": "user123",
        "target_scores": {"overall": 1500},
        "performance_data": [
            {
                "date": "2023-10-01",
                "questions": [
                    {
                        "time_spent_seconds": 60,
                        "skill": "Heart of Algebra",
                        "difficulty": "Medium",
                        "domain": "Math",
                        "subject": "Algebra",
                        "is_correct": True
                    }
                ]
            }
        ]
    }

    response = client.post("/guideline", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["user_id"] == "user123"
    assert data["guideline"] == "This is a cached guideline."
    assert data["cached"] is True
