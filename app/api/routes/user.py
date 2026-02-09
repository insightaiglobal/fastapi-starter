from fastapi import APIRouter, Request, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.user import UserPublic, UserUpdate
from app.services.user import find_by_id, update as update_user
from app.utils.security import verify_password


router = APIRouter()


@router.get("/me", response_model=UserPublic)
def me(request: Request):
    return getattr(request.state, "user", None)


@router.put("/me", response_model=UserPublic)
def update_me(
    payload: UserUpdate,
    request: Request,
    db: Session = Depends(get_db),
):
    user = getattr(request.state, "user", None)
    if payload.password is not None:
        if not user.password or not verify_password(
            payload.old_password, user.password
        ):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid old password"
            )
    return update_user(db, user.id, payload)
