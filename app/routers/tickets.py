from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from app.database import get_db
from app.models.ticket import Ticket
from app.models.movie import Movie
from app.models.user import User
from app.schemas.ticket import TicketCreate, TicketResponse,TicketWithMovie
from app.core.security import get_current_user
from app.core.dependencies import get_current_admin
router = APIRouter(prefix="/tickets", tags=["Tickets"])




@router.post("/", response_model=TicketResponse)
async def create_ticket(
    ticket_data: TicketCreate,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    # Проверяем фильм
    result = await db.execute(
        select(Movie).where(Movie.id == ticket_data.movie_id)
    )
    movie = result.scalar_one_or_none()

    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")

    # Проверяем доступные места
    if movie.available_tickets <= 0:
        raise HTTPException(
            status_code=400,
            detail="No available tickets"
        )

    # Уменьшаем количество мест
    movie.available_tickets -= 1

    new_ticket = Ticket(
        user_id=current_user.id,
        movie_id=movie.id,
    )

    db.add(new_ticket)
    await db.commit()
    await db.refresh(new_ticket)

    return new_ticket



# @router.get("/", response_model=list[TicketResponse])
# async def get_my_tickets(
#     db: AsyncSession = Depends(get_db),
#     current_user = Depends(get_current_user)
# ):
#     result = await db.execute(
#         select(Ticket).where(Ticket.user_id == current_user.id)
#     )
#     return result.scalars().all()
from sqlalchemy.orm import selectinload

@router.get("/", response_model=list[TicketWithMovie])
async def get_my_tickets(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    result = await db.execute(
        select(Ticket)
        .options(selectinload(Ticket.movie))
        .where(Ticket.user_id == current_user.id)
    )

    return result.scalars().all()










@router.get("/{ticket_id}", response_model=TicketResponse)
async def get_ticket(
    ticket_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    result = await db.execute(
        select(Ticket).where(Ticket.id == ticket_id)
    )
    ticket = result.scalar_one_or_none()

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    # 🔥 ЗАЩИТА
    if ticket.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    return ticket




@router.delete("/{ticket_id}")
async def delete_ticket(
    ticket_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(Ticket).where(Ticket.id == ticket_id)
    )
    ticket = result.scalar_one_or_none()

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    if ticket.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed")

    await db.delete(ticket)
    await db.commit()

    return {"message": "Ticket deleted successfully"}










@router.patch("/{ticket_id}/close", response_model=TicketResponse)
async def close_ticket(
    ticket_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    result = await db.execute(
        select(Ticket).where(Ticket.id == ticket_id)
    )
    ticket = result.scalar_one_or_none()

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    if ticket.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    ticket.status = "CLOSED"

    await db.commit()
    await db.refresh(ticket)

    return ticket
