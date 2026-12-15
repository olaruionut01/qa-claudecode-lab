from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    APP_ENV: str = "development"
    DATABASE_URL: str = "sqlite:///./taskflow.db"
    LOCKOUT_SECONDS: int = 300
    SESSION_IDLE_SECONDS: int = 1800
    APP_BUGS: str = ""


@lru_cache
def get_settings() -> Settings:
    return Settings()
