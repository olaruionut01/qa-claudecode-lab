from functools import lru_cache
from pathlib import Path
from typing import Literal
from urllib.parse import urlencode

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import make_url

APP_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = APP_DIR / ".env"


def _resolve_sqlite_url(url: str) -> str:
    """Resolve a relative SQLite database path against APP_DIR.

    Absolute SQLite paths, in-memory and URI-form databases, and non-SQLite
    URLs are returned unchanged.
    """
    parsed = make_url(url)
    if parsed.get_backend_name() != "sqlite":
        return url
    database = parsed.database
    if not database or database == ":memory:" or database.startswith("file:"):
        return url
    path = Path(database)
    if path.is_absolute():
        return url
    resolved = (APP_DIR / path).resolve().as_posix()
    # Build the string directly: render_as_string() would percent-encode "C:".
    query = f"?{urlencode(parsed.query, doseq=True)}" if parsed.query else ""
    return f"{parsed.drivername}:///{resolved}{query}"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ENV_FILE, extra="ignore")

    APP_ENV: Literal["development", "test", "production"] = "development"
    DATABASE_URL: str = Field(default="sqlite:///./taskflow.db", validate_default=True)
    LOCKOUT_SECONDS: int = 300
    SESSION_IDLE_SECONDS: int = 1800
    APP_BUGS: str = ""

    @field_validator("DATABASE_URL")
    @classmethod
    def _resolve_relative_sqlite_path(cls, value: str) -> str:
        return _resolve_sqlite_url(value)


@lru_cache
def get_settings() -> Settings:
    return Settings()
