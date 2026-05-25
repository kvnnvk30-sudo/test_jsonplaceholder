import pytest


from dist.test.API_test.conftest import client


def test_api(client):
    url = f"{client.base_url}/posts/1"
    response =client.get(url)
    assert response.status_code == 200
    data=response.json()
    for field in ["id","title","body"]:
        assert field in data
        assert data["id"]==1


def test_get_all_posts(client):
    url = f"{client.base_url}/posts"
    response=client.get(url)
    assert response.status_code == 200
    data=response.json()
    assert len(data)==100
    assert isinstance(data,list)


def test_create_post(client):
    url = f"{client.base_url}/posts"
    payload={
    "title": "my post",
    "body": "hello world",
    "userId": 1
}
    response=client.post(url,json=payload)
    assert response.status_code == 201
    data=response.json()
    assert data["title"]=="my post"


def test_get_comments(client):
    url = f"{client.base_url}/posts/1/comments"
    response=client.get(url)
    assert response.status_code == 200
    comments=response.json()
    assert len(comments)==5
    for comment in comments:
        assert "email" in comment
        assert comment["email"]
