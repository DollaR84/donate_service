from functools import lru_cache
from typing import Optional

from pydantic import BaseModel, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

from .base import PostgresConfig, TelegramConfig


class RedisConfig(BaseModel):
    host: str
    port: int = 6379
    db: int = 6

    url: Optional[str] = None

    @field_validator("port")
    @classmethod
    def validate_port(cls, value: int) -> int:
        if not 0 < value < 65535:
            raise ValueError("invalid redis port")
        return value

    @property
    def uri(self) -> str:
        uri = f"redis://{self.host}:{self.port}/{self.db}"
        return self.url if self.url else uri


class BotConfig(BaseSettings):
    model_config = SettingsConfigDict(env_nested_delimiter="__", extra="ignore")

    db: PostgresConfig
    redis: RedisConfig
    telegram: TelegramConfig


@lru_cache(maxsize=1)
def get_bot_config() -> BotConfig:
    return BotConfig()
