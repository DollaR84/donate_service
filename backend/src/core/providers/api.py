from dishka import from_context, Provider, Scope, provide
from fastapi.templating import Jinja2Templates

from application.services import LiqPayService, TelegramNotifierService

from core.config import AppConfig
from core.config.base import PostgresConfig


class ApiProvider(Provider):

    config = from_context(provides=AppConfig, scope=Scope.APP)

    @provide(scope=Scope.APP)
    async def get_db_config(self, config: AppConfig) -> PostgresConfig:
        return config.db

    @provide(scope=Scope.APP)
    async def get_templates(self, config: AppConfig) -> Jinja2Templates:
        return Jinja2Templates(directory=config.api.templates)

    @provide(scope=Scope.APP)
    async def get_liqpay_service(self, config: AppConfig) -> LiqPayService:
        return LiqPayService(config.liqpay)

    @provide(scope=Scope.APP)
    async def get_telegram_notifier_service(self, config: AppConfig) -> TelegramNotifierService:
        return TelegramNotifierService(config.telegram)
