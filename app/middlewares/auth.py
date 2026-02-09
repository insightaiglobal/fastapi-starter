from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from fastapi import Request, status
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.database.models.user import User
from app.utils.security import decode_access_token

EXCLUDE_PATHS = [
    "/auth/register",
    "/auth/login",
]


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, next):
        if request.method == "OPTIONS":
            return await next(request)

        if request.url.path in EXCLUDE_PATHS:
            return await next(request)

        token = None
        auth_header = request.headers.get("Authorization")

        if auth_header and auth_header.startswith("Bearer "):
            token = auth_header.split(" ")[1]
        else:
            token = request.cookies.get("access_token")

        if not token:
            return JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={"error": "Unauthorized"},
            )

        try:
            email = decode_access_token(token)

            db: Session = SessionLocal()
            user = db.query(User).filter(User.email == email).first()

            db.close()

            if not user:
                return JSONResponse(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    content={"error": "Unauthorized"},
                )

            request.state.user = user

        except Exception:
            return JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={"error": "Unauthorized"},
            )

        return await next(request)
