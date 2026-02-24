from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime
from app.models.user import Role



class MovieCreate(BaseModel):
    title: str
    description: str
    total_seats: int
    duration_minutes: int
    release_date: datetime

class MovieResponse(BaseModel):
    id: int
    title: str
    description: str | None
    total_seats: int

    available_tickets: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
