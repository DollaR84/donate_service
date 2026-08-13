from typing import AsyncIterable

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.redis import RedisStorage

from dishka import from_context, Provider, Scope, provide
from redis.asyncio import Redis

from core.config import BotConfig
from core.config.base import PostgresConfig


class BotProvider(Provider):

    config = from_context(provides=BotConfig, scope=Scope.APP)

    @provide(scope=Scope.APP)
    async def get_db_config(self, config: BotConfig) -> PostgresConfig:
        return config.db

    @provide(scope=Scope.APP)
    async def get_redis(self, config: BotConfig) -> AsyncIterable[Redis]:
        redis = Redis.from_url(
            config.redis.uri,
            encoding="utf-8",
            decode_responses=True,
        )
        yield redis
        await redis.aclose()

    @provide(scope=Scope.APP)
    async def get_fsm_storage(self, redis: Redis) -> RedisStorage:
        return RedisStorage(redis=redis)

    @provide(scope=Scope.APP)
    async def get_bot(self, config: BotConfig) -> AsyncIterable[Bot]:
        bot = Bot(
            token=config.telegram.token.get_secret_value(),
            default=DefaultBotProperties(parse_mode=ParseMode.HTML),
        )
        yield bot
        await bot.session.close()

    @provide(scope=Scope.APP)
    async def get_dispatcher(self, storage: RedisStorage) -> Dispatcher:
        return Dispatcher(storage=storage)
