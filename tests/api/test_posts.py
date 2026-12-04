import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_post():

    response = requests.get(f"{BASE_URL}/posts/1")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert "title" in data
    assert "body" in data


def test_create_post():

    payload = {
        "title": "My automation test",
        "body": "Testing API with Python and Requests",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=payload
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]


def test_delete_post():

    response = requests.delete(
        f"{BASE_URL}/posts/1"
    )

    assert response.status_code == 200

    data = response.json()

    assert data == {}