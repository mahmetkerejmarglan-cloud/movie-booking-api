from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime
from app.core.dependencies import get_current_admin
from app.models.user import User
from app.database import get_db
from app.models.movie import Movie
from app.schemas.movie import MovieCreate, MovieResponse
from app.core.dependencies import require_admin

router = APIRouter(prefix="/movies", tags=["Movies"])








@router.post("/", response_model=MovieResponse)
async def create_movie(
    movie: MovieCreate,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(require_admin)
):
    new_movie = Movie(
    title=movie.title,
    description=movie.description,
    total_seats=movie.total_seats,
    duration_minutes=movie.duration_minutes,
    release_date=movie.release_date,
    available_tickets=movie.total_seats
)


    db.add(new_movie)
    await db.commit()
    await db.refresh(new_movie)

    return new_movie


@router.get("/", response_model=list[MovieResponse])
async def get_movies(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, le=100),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Movie)
        .offset(skip)
        .limit(limit)
    )
    movies = result.scalars().all()
    return movies


@router.get("/{movie_id}", response_model=MovieResponse)
async def get_movie(movie_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Movie).where(Movie.id == movie_id))
    movie = result.scalar_one_or_none()

    if not movie:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Movie not found"
        )

    return movie


@router.delete("/{movie_id}")
async def delete_movie(
    movie_id: int,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_current_admin),
):
    result = await db.execute(
        select(Movie).where(Movie.id == movie_id)
    )
    movie = result.scalar_one_or_none()

    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")

    await db.delete(movie)
    await db.commit()

    return {"message": "Movie deleted successfully"}
