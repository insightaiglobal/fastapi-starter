from pydantic import BaseModel, EmailStr, Field, field_validator
from app.utils.common import validate_password


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field()
    full_name: str = Field(min_length=3, max_length=100)

    @field_validator("password")
    @classmethod
    def validate_password_field(cls, v: str) -> str:
        return validate_password(v)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field()

    @field_validator("password")
    @classmethod
    def validate_password_field(cls, v: str) -> str:
        return validate_password(v)


class TokenResponse(BaseModel):
    access_token: str
