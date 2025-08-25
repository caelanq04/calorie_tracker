import enum
import uuid
from fastapi_users import schemas
from typing import Optional


class UserRole(str, enum.Enum):
    coach = "coach"
    client = "client"


class UserRead(schemas.BaseUser[uuid.UUID]):
    role: UserRole


class UserCreate(schemas.BaseUserCreate):
    role: UserRole


class UserUpdate(schemas.BaseUserUpdate):
    role: Optional[UserRole] = None
