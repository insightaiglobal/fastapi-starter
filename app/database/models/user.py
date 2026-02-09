from sqlalchemy import (
    Boolean,
    Column,
    String,
    text,
    Enum as SqlEnum,
)
from app.database.models.base import Base
import enum


class UserRole(str, enum.Enum):
    user = "user"
    admin = "admin"


class User(Base):
    __tablename__ = "users"

    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String)
    full_name = Column(String)
    is_active = Column(Boolean, nullable=False, server_default=text("true"))
    role = Column(SqlEnum(UserRole, name="user_role_enum"), nullable=False, server_default=UserRole.user.value)
