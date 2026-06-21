import pytest


@pytest.mark.django_db
def test_register_user(api_client):
    resp = api_client.post(
        "/api/v1/users/register/",
        {
            "username": "newuser",
            "email": "new@example.com",
            "password": "strongpass123",
            "first_name": "New",
            "last_name": "User",
            "role": "lawyer",
        },
        format="json",
    )
    assert resp.status_code == 201
    assert resp.data["username"] == "newuser"


@pytest.mark.django_db
def test_obtain_jwt(api_client, user):
    resp = api_client.post(
        "/api/auth/token/",
        {"username": user.username, "password": "testpass123"},
        format="json",
    )
    assert resp.status_code == 200
    assert "access" in resp.data
    assert "refresh" in resp.data


@pytest.mark.django_db
def test_me_endpoint_requires_auth(api_client):
    resp = api_client.get("/api/v1/users/me/")
    assert resp.status_code == 401


@pytest.mark.django_db
def test_me_endpoint_authenticated(auth_client, user):
    resp = auth_client.get("/api/v1/users/me/")
    assert resp.status_code == 200
    assert resp.data["username"] == user.username
