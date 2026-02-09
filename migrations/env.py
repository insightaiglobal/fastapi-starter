import os
from dotenv import load_dotenv
from logging.config import fileConfig
from alembic import context
from sqlalchemy import create_engine, pool

load_dotenv()

config = context.config
config.set_main_option("sqlalchemy.url", os.getenv("DATABASE_URL"))

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

from app.database.models.base import Base
from app.database.models import (
    user,
)

target_metadata = Base.metadata


def run_migrations_online() -> None:
    connectable = create_engine(
        os.getenv("DATABASE_URL"),
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
            compare_server_default=True,
        )

        with context.begin_transaction():
            context.run_migrations()


run_migrations_online()
