from pydantic import BaseModel, ConfigDict
from datetime import datetime
from app.schemas.movie import MovieResponse

class TicketCreate(BaseModel):
    movie_id: int


class TicketResponse(BaseModel):
    id: int
    user_id: int
    movie_id: int
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TicketWithMovie(BaseModel):
    id: int
    status: str
    created_at: datetime
    movie: MovieResponse

    model_config = ConfigDict(from_attributes=True)