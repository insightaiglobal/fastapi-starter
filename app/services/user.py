from typing import List
import math
from sqlalchemy import UUID, desc, or_
from sqlalchemy.orm import Session
from app.database.models.user import User
from app.schemas.user import UserFilter, UserRequest, UserUpdate
from app.services.base import build_model_conditions
from app.utils.security import hash_password

FILTER_FIELDS = [
    "id",
    "email",
    "full_name",
    "is_active",
    "role",
]


def find_one(db: Session, filter: UserFilter) -> User | None:
    conds = build_model_conditions(User, filter, FILTER_FIELDS)
    return db.query(User).filter(*conds).first()


def find_all(
    db: Session,
    limit: int = 20,
    page: int = 1,
    keyword: str | None = None,
    filter: UserFilter | None = None,
) -> dict:
    q = db.query(User)
    if filter is not None:
        conds = build_model_conditions(User, filter, FILTER_FIELDS)
        if conds:
            q = q.filter(*conds)
    if keyword:
        like = f"%{keyword}%"
        q = q.filter(or_(User.email.ilike(like), User.full_name.ilike(like)))
    total = q.count()
    total_pages = math.ceil(total / limit) if total else 0
    offset = (page - 1) * limit
    items = q.order_by(desc(User.created_at)).offset(offset).limit(limit).all()
    return {"items": items, "total_pages": total_pages, "current_page": page}


def create(db: Session, data: UserRequest) -> User:
    user = User(
        email=data.email,
        password=hash_password(data.password) if data.password else None,
        full_name=data.full_name,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def find_by_role(db: Session, role: str) -> User | None:
    return db.query(User).filter(User.role == role).first()


def find_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email).first()


def find_by_id(db: Session, id: UUID) -> User | None:
    return db.query(User).filter(User.id == id).first()


def delete(db: Session, user: User) -> None:
    db.delete(user)
    db.commit()


def update(db: Session, id: UUID, data: UserUpdate) -> User:
    user = find_by_id(db, id)
    if data.password is not None:
        user.password = hash_password(data.password)
    if data.full_name is not None:
        user.full_name = data.full_name
    db.commit()
    db.refresh(user)
    return user
