from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel, Field, field_validator, model_validator
from app.database.models.user import UserRole
from app.utils.common import validate_password


class UserRequest(BaseModel):
    email: str
    password: Optional[str] = None
    full_name: str


class UserPublic(BaseModel):
    id: UUID
    email: str
    full_name: Optional[str] = None
    role: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class UserFilter(BaseModel):
    id: Optional[UUID] = None
    email: Optional[str] = None
    full_name: Optional[str] = None
    is_active: Optional[bool] = None
    role: Optional[UserRole] = None


class UserUpdate(BaseModel):
    password: Optional[str] = Field(default=None)
    old_password: Optional[str] = Field(default=None, min_length=8, max_length=100)
    full_name: Optional[str] = Field(default=None, min_length=3, max_length=100)

    @field_validator("password")
    @classmethod
    def validate_password_field(cls, v: str | None) -> str | None:
        if v is None:
            return v
        return validate_password(v)

    @model_validator(mode="after")
    def validate_any_field(self):
        if self.password is None and self.full_name is None:
            raise ValueError("Provide at least one field: password or full_name")
        if self.password is not None and self.old_password is None:
            raise ValueError("old_password is required")
        return self
