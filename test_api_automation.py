import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"


#GET
def test_get_posts():
    response = requests.get(BASE_URL)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    first_post = data[0]
    assert "id" in first_post
    assert "title" in first_post

#POST
def test_post_post():
    payload = {
        "title": "My Test Post",
        "body": "This is a test post for pytest",
        "userId": 101
    }
    response = requests.post(BASE_URL, json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data  # JSONPlaceholder returns a new ID


#PUT
def test_put_post():
    post_id = 1
    payload = {
        "id": post_id,
        "title": "Updated Title",
        "body": "Updated body content",
        "userId": 1
    }
    response = requests.put(f"{BASE_URL}/{post_id}", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == post_id
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]

#DELETE
def test_delete_post():
    post_id = 1
    response = requests.delete(f"{BASE_URL}/{post_id}")
    assert response.status_code == 200