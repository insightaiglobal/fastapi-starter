from dotenv import load_dotenv
import os
from fastapi import Request
from app.validators.regex import WHITESPACE

load_dotenv()


def is_production():
    return os.getenv("ENVIRONMENT") == "production"


def validate_password(value: str) -> str:
    if len(value) < 8:
        raise ValueError("Password must contain at least 8 characters")
    if len(value) > 100:
        raise ValueError("Password must contain no more than 100 characters")
    if WHITESPACE.search(value):
        raise ValueError("Password must not contain spaces")
    return value


def is_web_client(request: Request) -> bool:
    client_type = request.headers.get("X-Client-Type", "").lower()
    return client_type == "web"


def get_frontend_origin() -> str:
    return os.getenv("FRONTEND_ORIGIN")
