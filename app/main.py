from fastapi import FastAPI
from app.routers import auth, movies, tickets
from app.core.dependencies import get_current_user
from app.models.user import User
from fastapi import Depends
from app.database import AsyncSessionLocal
from app.database import engine, Base
from sqlalchemy import select
from app.core.security import hash_password
from app.models.movie import Movie

app = FastAPI(title="Movie Booking API")

app.include_router(auth.router)
app.include_router(movies.router)
app.include_router(tickets.router)

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/me")
async def get_me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "role": current_user.role
    }


@app.on_event("startup")
async def create_admin():
    async with AsyncSessionLocal() as db:
        result = await db.execute(select(User).where(User.email == "admin@email.com"))
        admin = result.scalar_one_or_none()

        if not admin:
            new_admin = User(
                email="admin@email.com",
                hashed_password=hash_password("123456"),
                role="ADMIN",
                is_active=True,
                is_admin=True
            )
            db.add(new_admin)
            await db.commit()

# @app.on_event("startup")
# async def on_startup():
#     async with engine.begin() as conn:
#         await conn.run_sync(Base.metadata.create_all)


