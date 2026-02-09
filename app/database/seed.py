from faker import Faker
import random
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.database.models.user import User, UserRole
from app.utils.security import hash_password

fake = Faker()
Faker.seed(42)
random.seed(42)


def seed_users(db: Session, count: int = 100) -> int:
    users: list[User] = []
    users.append(
        User(
            email="admin@gmail.com",
            password=hash_password("12345678"),
            full_name="Administrator",
            role=UserRole.admin.value,
        )
    )
    for _ in range(count):
        users.append(
            User(
                email=fake.unique.email(),
                password=hash_password("12345678"),
                full_name=fake.name(),
                role=UserRole.user.value,
            )
        )
    db.add_all(users)
    print(f"Generated {count + 1} users successfully.")


def main():
    db = SessionLocal()
    try:
        seed_users(db, 50)
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
