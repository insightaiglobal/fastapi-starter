from contextlib import asynccontextmanager
from datetime import datetime, timezone
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os
from app.api.routes import auth, user
from app.api.routes.admin import (
    user as admin_user,
)
from app.core.database import SessionLocal
import app.database.models  # Do not remove
from app.middlewares.auth import AuthMiddleware
from app.utils.common import is_production

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    print(f"Server Local Time: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}")
    print(
        f"Server UTC Time: {datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")}"
    )
    yield


app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_ORIGIN")] if is_production() else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(AuthMiddleware)
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(user.router, prefix="/user", tags=["User"])
app.include_router(admin_user.router)
