import pytest


@pytest.mark.asyncio
async def test_register_user(client):
    response = await client.post(
        "/api/v1/users/",
        json={"email": "test@example.com", "password": "password123", "full_name": "Test User"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert "hashed_password" not in data


@pytest.mark.asyncio
async def test_login_success(client):
    await client.post(
        "/api/v1/users/",
        json={"email": "login@example.com", "password": "password123"},
    )
    response = await client.post(
        "/api/v1/auth/token",
        data={"username": "login@example.com", "password": "password123"},
    )
    assert response.status_code == 200
    assert "access_token" in response.json()


@pytest.mark.asyncio
async def test_login_wrong_password(client):
    await client.post(
        "/api/v1/users/",
        json={"email": "user@example.com", "password": "correct_pass"},
    )
    response = await client.post(
        "/api/v1/auth/token",
        data={"username": "user@example.com", "password": "wrong_pass"},
    )
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_get_me(client):
    await client.post(
        "/api/v1/users/",
        json={"email": "me@example.com", "password": "password123"},
    )
    login = await client.post(
        "/api/v1/auth/token",
        data={"username": "me@example.com", "password": "password123"},
    )
    token = login.json()["access_token"]

    response = await client.get(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 200
    assert response.json()["email"] == "me@example.com"
