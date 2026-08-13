import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from dishka.integrations.aiogram import setup_dishka

from core.config import BotConfig, get_bot_config
from core.container import create_container

from .handlers import router as bot_router


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        stream=sys.stdout,
    )
    logger = logging.getLogger(__name__)

    config: BotConfig = get_bot_config()
    container = create_container(config)

    bot = await container.get(Bot)
    dp = await container.get(Dispatcher)
    dp.include_router(bot_router)
    setup_dishka(container, router=dp, auto_inject=True)

    logger.info("Starting Telegram Bot long-polling...")
    try:
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot)

    except Exception as e:
        logger.exception("Bot crashed with error: %s", str(e))
    finally:
        await container.close()
        logger.info("Bot container and resources successfully closed.")


if __name__ == "__main__":
    asyncio.run(main())
