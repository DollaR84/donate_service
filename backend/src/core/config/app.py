from functools import lru_cache
from typing import Literal

from pydantic import BaseModel, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

from .base import PostgresConfig, TelegramConfig


class APIConfig(BaseModel):
    title: str
    description: str
    version: str
    templates: str

    secret_key: str
    max_age: int = 3600
    same_site: Literal["lax", "strict", "none"] = "lax"
    https_only: bool = True
    debug: bool = False

    allow_credentials: bool = True
    allow_origins: list[str] = Field(default_factory=list)
    allow_methods: list[str] = ["GET", "POST"]
    allow_headers: list[str] = ["*"]


class LiqPayConfig(BaseModel):
    private_key: SecretStr


class AppConfig(BaseSettings):
    model_config = SettingsConfigDict(env_nested_delimiter="__", extra="ignore")

    db: PostgresConfig
    api: APIConfig
    liqpay: LiqPayConfig
    telegram: TelegramConfig


@lru_cache(maxsize=1)
def get_app_config() -> AppConfig:
    return AppConfig()
