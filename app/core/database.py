from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os
from app.utils.common import is_production

load_dotenv()

DB_URL = os.getenv("DATABASE_URL")
engine = create_engine(
    DB_URL,
    pool_pre_ping=True,
    connect_args={
        "sslmode": "require" if is_production() else "disable",
        "keepalives": 1,
        "keepalives_idle": 120,
        "keepalives_interval": 30,
        "keepalives_count": 3,
    },
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
