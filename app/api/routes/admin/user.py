from uuid import UUID
from fastapi import APIRouter, Depends, Query, HTTPException, status
from app.core.database import get_db
from app.dependencies.auth import require_admin
from sqlalchemy.orm import Session
from app.database.models.user import UserRole
from app.schemas.base import BaseListResponse
from app.schemas.user import UserPublic
from app.services.user import (
    find_all as find_all_user,
    find_by_id as find_user_by_id,
    delete as delete_user,
)


router = APIRouter(
    prefix="/admin/user",
    tags=["Admin User"],
    dependencies=[Depends(require_admin)],
)


@router.get("", response_model=BaseListResponse[UserPublic])
def list(
    limit: int = Query(20, ge=1, le=100),
    page: int = Query(1, ge=1),
    keyword: str | None = Query(None, min_length=1),
    db: Session = Depends(get_db),
):
    return find_all_user(db, limit=limit, page=page, keyword=keyword)


@router.delete("/{id}", response_model=dict)
def delete(id: UUID, db: Session = Depends(get_db)):
    user = find_user_by_id(db, id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    if user.role == UserRole.admin:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot delete admin user"
        )
    delete_user(db, user)
    return {"success": True}
