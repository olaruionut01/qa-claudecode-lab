from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from taskflow.config import get_settings


class Base(DeclarativeBase):
    pass


_database_url = get_settings().DATABASE_URL
_connect_args = {"check_same_thread": False} if _database_url.startswith("sqlite") else {}

engine = create_engine(_database_url, connect_args=_connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


def init_db() -> None:
    # Import models so their tables are registered on Base.metadata.
    from taskflow import models  # noqa: F401

    Base.metadata.create_all(engine)
