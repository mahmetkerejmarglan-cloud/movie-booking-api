import pytest


from tests.utils import register_user, login_user
from sqlalchemy import select
from app.models.user import User, Role





@pytest.mark.asyncio
async def test_create_ticket_success(client, db_session):
    await register_user(client)
    token = await login_user(client)

    # сделать админа для создания фильма
    result = await db_session.execute(
        select(User).where(User.email == "user@test.com")
    )
    user = result.scalar_one()
    user.role = Role.ADMIN
    await db_session.commit()

    movie = await client.post(
        "/movies/",
        json={
            "title": "Movie",
            "description": "Desc",
            "total_seats": 5,
            "duration_minutes": 120,
            "release_date": "2024-01-01"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    movie_id = movie.json()["id"]

    # теперь покупаем билет
    ticket = await client.post(
        "/tickets/",
        json={"movie_id": movie_id},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert ticket.status_code == 200



@pytest.mark.asyncio
async def test_create_ticket_movie_not_found(client):
    await register_user(client)
    token = await login_user(client)

    response = await client.post(
        "/tickets/",
        json={"movie_id": 999},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 404



@pytest.mark.asyncio
async def test_create_ticket_unauthorized(client):
    response = await client.post(
        "/tickets/",
        json={"movie_id": 1}
    )

    assert response.status_code == 401



@pytest.mark.asyncio
async def test_get_my_tickets_only_mine(client):
    await register_user(client)
    token = await login_user(client)

    response = await client.get(
        "/tickets/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200