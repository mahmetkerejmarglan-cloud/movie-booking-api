from fastapi import FastAPI
from app.routers import auth
from app.core.dependencies import get_current_user
from app.models.user import User
from fastapi import Depends

app = FastAPI(title="Movie Booking API")

app.include_router(auth.router)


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