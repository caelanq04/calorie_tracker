import enum
from sqlalchemy import Column, Enum
from sqlalchemy.orm import relationship
from core.database import Base
from fastapi_users.db import SQLAlchemyBaseUserTableUUID


class UserRole(str, enum.Enum):
    client = ("client",)
    coach = "coach"


class User(SQLAlchemyBaseUserTableUUID, Base):
    role = (Column(Enum(UserRole), nullable=False),)

    daily_logs = relationship(
        "DailyLog", back_populates="user", cascade="all, delete-orphan"
    )
    clients = relationship(
        "CoachClientLink",
        foreign_keys="CoachClientLink.coach_id",
        back_populates="coach",
    )
    coaches = relationship(
        "CoachClientLink",
        foreign_keys="CoachClientLink.client_id",
        back_populates="client",
    )
