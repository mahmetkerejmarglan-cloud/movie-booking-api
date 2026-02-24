from sqlalchemy import String, Boolean, DateTime, Enum
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
import enum
from sqlalchemy.orm import relationship
from app.database import Base


class Role(str, enum.Enum):
    USER = "USER"
    ADMIN = "ADMIN"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String, nullable=False)
    is_admin: Mapped[bool] = mapped_column(Boolean, default=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)  #!!!!!!!!!!!!!!!!!!!
    role: Mapped[Role] = mapped_column(Enum(Role), default=Role.USER)

    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )


    tickets = relationship(
        "Ticket",
         back_populates="user",
        cascade="all, delete"
    )