from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    postgres_user: str
    postgres_password: str
    postgres_db: str
    postgres_host: str = "127.0.0.1"
    postgres_port: int = 5433
    secret_key: str = Field(min_length=32)
    access_token_expire_minutes: int = 30

    model_config = SettingsConfigDict(env_file=ENV_FILE, extra="ignore")


settings = Settings()
