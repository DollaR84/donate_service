from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from starlette.middleware.sessions import SessionMiddleware

from core.config.app import APIConfig

from .routes import router_donations, router_root


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    yield
    await app.state.dishka_container.close()


class FastAPIApp:

    def __init__(self, config: APIConfig):
        self.config: APIConfig = config

        self._app: FastAPI = FastAPI(
            title=self.config.title,
            version=self.config.version,
            description=self.config.description,
            debug=self.config.debug,
            lifespan=lifespan,
            root_path="/",
        )

        self._app.add_middleware(
            CORSMiddleware,
            allow_origins=self.config.allow_origins,
            allow_credentials=self.config.allow_credentials,
            allow_methods=self.config.allow_methods,
            allow_headers=self.config.allow_headers,
        )

        self._app.add_middleware(
            SessionMiddleware,
            secret_key=self.config.secret_key,
            max_age=self.config.max_age,
            same_site=self.config.same_site,
            https_only=self.config.https_only,
        )

        self.register_routers()

    def register_routers(self) -> None:
        self._app.include_router(router_root, tags=["root"])
        self._app.include_router(router_donations, tags=["donations"])

    @property
    def app(self) -> FastAPI:
        return self._app
