import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_single_post_returns_200():
    """Verify fetching a valid post returns HTTP 200 and expected fields."""
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "title" in data
    assert "body" in data


def test_get_posts_filtered_by_user_id():
    """Verify filtering posts by userId returns only matching posts."""
    response = requests.get(f"{BASE_URL}/posts", params={"userId": 1}, timeout=10)
    assert response.status_code == 200
    posts = response.json()
    assert len(posts) > 0
    assert all(post["userId"] == 1 for post in posts)


def test_create_new_post_returns_201():
    """Verify creating a new post via POST returns HTTP 201 and payload."""
    payload = {
        "title": "Automated API Test Post",
        "body": "Testing POST endpoint on JSONPlaceholder",
        "userId": 1,
    }
    response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)
    assert response.status_code == 201
    created = response.json()
    assert created["title"] == payload["title"]
    assert created["userId"] == payload["userId"]
    assert "id" in created


def test_get_nonexistent_post_returns_404():
    """Negative test: requesting a non-existent post ID returns HTTP 404."""
    response = requests.get(f"{BASE_URL}/posts/99999", timeout=10)
    assert response.status_code == 404
