from fastapi.testclient import TestClient
from unittest.mock import patch

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "OK"


@patch("app.services.page_service.get_page_by_page_id")
def test_get_page_by_id(mock_get_page):
    mock_get_page.return_value = {
        "_id": "123",
        "linkedin_page_id": "deepsolv",
        "name": "DeepSolv",
        "followers_count": 25000
    }

    response = client.get("/api/v1/pages/deepsolv")

    assert response.status_code == 200
    assert response.json()["name"] == "DeepSolv"


@patch("app.services.page_service.search_pages")
def test_search_pages(mock_search):
    mock_search.return_value = [
        {
            "_id": "1",
            "linkedin_page_id": "abc",
            "name": "ABC Corp",
            "followers_count": 30000
        }
    ]

    response = client.get(
        "/api/v1/pages?followers_min=20000&followers_max=40000"
    )

    assert response.status_code == 200
    assert response.json()["count"] == 1
