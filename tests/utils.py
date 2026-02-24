from sqlalchemy import select
from app.models.user import User

async def register_user(client, email="user@test.com"):
    await client.post(
        "/auth/register",
        json={"email": email, "password": "123456"}
    )

async def login_user(client, email="user@test.com"):
    response = await client.post(
        "/auth/login",
        data={"username": email, "password": "123456"}
    )
    return response.json()["access_token"]