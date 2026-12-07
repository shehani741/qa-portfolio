import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10  # seconds


def test_get_single_post_returns_200_and_correct_fields():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=TIMEOUT)
    assert response.status_code == 200
    post = response.json()
    assert post["id"] == 1
    assert set(post.keys()) == {"userId", "id", "title", "body"}


def test_get_all_posts_returns_100_items():
    response = requests.get(f"{BASE_URL}/posts", timeout=TIMEOUT)
    assert response.status_code == 200
    assert len(response.json()) == 100


def test_filter_posts_by_user():
    response = requests.get(f"{BASE_URL}/posts", params={"userId": 1}, timeout=TIMEOUT)
    assert response.status_code == 200
    posts = response.json()
    assert len(posts) > 0
    assert all(post["userId"] == 1 for post in posts)


def test_create_post_returns_201_and_echoes_data():
    new_post = {"title": "Test order", "body": "Created by test", "userId": 1}
    response = requests.post(f"{BASE_URL}/posts", json=new_post, timeout=TIMEOUT)
    assert response.status_code == 201
    created = response.json()
    assert created["title"] == new_post["title"]
    assert "id" in created


def test_update_post_returns_200():
    updated = {"id": 1, "title": "Updated title", "body": "Updated body", "userId": 1}
    response = requests.put(f"{BASE_URL}/posts/1", json=updated, timeout=TIMEOUT)
    assert response.status_code == 200
    assert response.json()["title"] == "Updated title"


def test_delete_post_returns_200():
    response = requests.delete(f"{BASE_URL}/posts/1", timeout=TIMEOUT)
    assert response.status_code == 200


@pytest.mark.parametrize("post_id", ["9999", "0", "abc"])
def test_missing_post_returns_404(post_id):
    response = requests.get(f"{BASE_URL}/posts/{post_id}", timeout=TIMEOUT)
    assert response.status_code == 404


def test_unknown_endpoint_returns_404():
    response = requests.get(f"{BASE_URL}/no-such-endpoint", timeout=TIMEOUT)
    assert response.status_code == 404


def test_response_is_json():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=TIMEOUT)
    assert "application/json" in response.headers["Content-Type"]


def test_response_time_is_acceptable():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=TIMEOUT)
    assert response.elapsed.total_seconds() < 3