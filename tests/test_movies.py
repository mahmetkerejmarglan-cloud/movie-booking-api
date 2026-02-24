import pytest


@pytest.mark.asyncio
async def test_delete_movie_not_admin(client):
    # register normal user
    await client.post(
        "/auth/register",
        json={"email": "user@test.com", "password": "123456"}
    )

    login = await client.post(
        "/auth/login",
        data={"username": "user@test.com", "password": "123456"}
    )

    token = login.json()["access_token"]

    # try delete
    response = await client.delete(
        "/movies/1",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 403