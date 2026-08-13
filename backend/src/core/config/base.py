from typing import Optional

from pydantic import BaseModel, field_validator, SecretStr


class PostgresConfig(BaseModel):
    username: str
    password: str
    name: str
    host: str
    port: int = 5432
    debug: bool = False

    ssl: bool = False
    url: Optional[str] = None

    @field_validator("port")
    @classmethod
    def validate_port(cls, value: int) -> int:
        if not 0 < value < 65535:
            raise ValueError("invalid db postgres port")
        return value

    @property
    def uri(self) -> str:
        uri = f"postgresql+asyncpg://{self.username}:{self.password}@{self.host}:{self.port}/{self.name}"
        return self.url if self.url else uri


class TelegramConfig(BaseModel):
    token: SecretStr
    admin_chat_id: int
