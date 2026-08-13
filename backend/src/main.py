import logging
import sys

from dishka.integrations.fastapi import setup_dishka
from fastapi import FastAPI

from api import FastAPIApp

from core.config import AppConfig, get_app_config

from core.container import create_container


def get_app() -> FastAPI:
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s  %(process)-7s %(module)-20s %(message)s',
        stream=sys.stdout,
    )

    config: AppConfig = get_app_config()
    _app = FastAPIApp(config.api).app

    container = create_container(config)
    setup_dishka(container, app=_app)
    return _app


app = get_app()
