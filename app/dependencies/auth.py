from fastapi import Request, HTTPException, status
from app.database.models.user import UserRole


def require_admin(request: Request):
    user = getattr(request.state, "user", None)
    if not user or user.role != UserRole.admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required",
        )
    return user
