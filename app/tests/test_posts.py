from fastapi.testclient import TestClient
from unittest.mock import patch

from app.main import app

client = TestClient(app)


@patch("app.services.post_service.get_posts_by_page_id")
def test_get_posts_by_page(mock_get_posts):
    mock_get_posts.return_value = [
        {
            "_id": "p1",
            "page_id": "deepsolv",
            "content": "Sample post",
            "likes_count": 10
        }
    ]

    response = client.get("/api/v1/posts/page/deepsolv")

    assert response.status_code == 200
    assert response.json()["count"] == 1


@patch("app.services.post_service.get_comments_by_post_id")
def test_get_comments_by_post(mock_get_comments):
    mock_get_comments.return_value = [
        {
            "_id": "c1",
            "post_id": "post123",
            "author_name": "User A",
            "content": "Nice post!"
        }
    ]

    response = client.get("/api/v1/posts/post123/comments")

    assert response.status_code == 200
    assert response.json()["count"] == 1
