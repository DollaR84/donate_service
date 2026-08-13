from dishka import AsyncContainer, make_async_container

from .config import AppConfig, BotConfig
from .providers import ApiProvider, AppProvider, BotProvider, DBProvider


def create_container(config: AppConfig | BotConfig) -> AsyncContainer:
    providers = [
        AppProvider(),
        DBProvider(),
    ]
    if isinstance(config, AppConfig):
        providers.append(ApiProvider())
    elif isinstance(config, BotConfig):
        providers.append(BotProvider())
    else:
        raise ValueError(
            f"create container can only be used for 'AppConfig' or 'BotConfig'. Cannot be used for '{type(config)}'"
        )

    container = make_async_container(
        *providers,
        context={
            (AppConfig if isinstance(config, AppConfig) else BotConfig): config
        },
    )
    return container
