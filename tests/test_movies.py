import pytest
from tests.utils import register_user, login_user
from sqlalchemy import select
from app.models.user import User, Role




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


@pytest.mark.asyncio
async def test_delete_movie_admin(client, db_session):
    # создаём админа
    await register_user(client, "admin@test.com")

    # вручную делаем админом через БД
    result = await db_session.execute(
        select(User).where(User.email == "admin@test.com")
    )
    admin = result.scalar_one()
    admin.role = Role.ADMIN
    await db_session.commit()

    token = await login_user(client, "admin@test.com")

    # создаём фильм
    movie = await client.post(
        "/movies/",
        json={
            "title": "Test",
            "description": "Desc",
            "total_seats": 10,
            "duration_minutes": 120,
            "release_date": "2024-01-01"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    movie_id = movie.json()["id"]

    # удаляем
    response = await client.delete(
        f"/movies/{movie_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200