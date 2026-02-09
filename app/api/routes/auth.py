from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.database.models.user import User
from app.schemas.auth import (
    LoginRequest,
    RegisterRequest,
    TokenResponse,
)
from app.services.user import (
    create as create_user,
    find_by_email as find_user_by_email,
)
from app.utils.common import is_production, is_web_client
from app.utils.constants import MAX_AGE
from app.utils.security import create_access_token, verify_password

router = APIRouter()


@router.post("/register", response_model=TokenResponse)
def register(
    data: RegisterRequest,
    request: Request,
    response: Response,
    db: Session = Depends(get_db),
):
    existing_user = db.query(User).filter(User.email == data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Email already registered",
        )
    user = create_user(db, data)
    token = create_access_token({"sub": user.email})

    if is_web_client(request):
        response = JSONResponse(content={"message": "Register successfully"})
        if is_production():
            response.set_cookie(
                key="access_token",
                value=token,
                httponly=True,
                secure=True,
                samesite="None",
                path="/",
                max_age=MAX_AGE,
            )
        else:
            response.set_cookie(
                key="access_token",
                value=token,
                httponly=True,
                secure=False,
                samesite="Lax",
                path="/",
                max_age=MAX_AGE,
            )
        return response

    return {"access_token": token}


@router.post("/login", response_model=TokenResponse)
def login(
    data: LoginRequest,
    request: Request,
    response: Response,
    db: Session = Depends(get_db),
):
    user = find_user_by_email(db, data.email)
    if not user or not verify_password(data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials"
        )
    token = create_access_token({"sub": user.email})

    if is_web_client(request):
        response = JSONResponse(content={"message": "Login successfully"})
        if is_production():
            response.set_cookie(
                key="access_token",
                value=token,
                httponly=True,
                secure=True,
                samesite="None",
                path="/",
                max_age=MAX_AGE,
            )
        else:
            response.set_cookie(
                key="access_token",
                value=token,
                httponly=True,
                secure=False,
                samesite="Lax",
                path="/",
                max_age=MAX_AGE,
            )
        return response

    return {"access_token": token}


@router.get("/logout")
def logout(response: Response):
    response = JSONResponse(content={"message": "Logout successfully"})
    response.delete_cookie(
        key="access_token",
        path="/",
        samesite="None" if is_production() else "Lax",
        secure=is_production(),
    )
    return response
