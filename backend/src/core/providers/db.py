from typing import AsyncGenerator

from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession

from application import interfaces
from core.config.base import PostgresConfig
from db import PostgresDbConnector
from db.base import BaseDbConnector
from db import gateways


class DBProvider(Provider):

    @provide(scope=Scope.APP)
    async def get_db(self, config: PostgresConfig) -> BaseDbConnector:
        return PostgresDbConnector(
            config.uri,
            config.debug,
            config.ssl
        )

    @provide(scope=Scope.APP)
    async def get_db_engine(self, db: BaseDbConnector) -> AsyncEngine:
        return db.engine

    @provide(scope=Scope.REQUEST)
    async def db_session(self, connector: BaseDbConnector) -> AsyncGenerator[AsyncSession, None]:
        async with connector.get_session() as session:
            try:
                yield session
                await session.commit()
            except Exception:
                await session.rollback()
                raise

    @provide(scope=Scope.REQUEST)
    async def donation_creator(self, session: AsyncSession) -> interfaces.CreateDonationInterface:
        return gateways.CreateDonationGateway(session)

    @provide(scope=Scope.REQUEST)
    async def donation_deliter(self, session: AsyncSession) -> interfaces.DeleteDonationInterface:
        return gateways.DeleteDonationGateway(session)

    @provide(scope=Scope.REQUEST)
    async def donation_getter(self, session: AsyncSession) -> interfaces.GetDonationInterface:
        return gateways.GetDonationGateway(session)

    @provide(scope=Scope.REQUEST)
    async def donation_updator(self, session: AsyncSession) -> interfaces.UpdateDonationInterface:
        return gateways.UpdateDonationGateway(session)

    @provide(scope=Scope.REQUEST)
    async def payment_event_creator(self, session: AsyncSession) -> interfaces.CreatePaymentEventInterface:
        return gateways.CreatePaymentEventGateway(session)

    @provide(scope=Scope.REQUEST)
    async def payment_event_deliter(self, session: AsyncSession) -> interfaces.DeletePaymentEventInterface:
        return gateways.DeletePaymentEventGateway(session)

    @provide(scope=Scope.REQUEST)
    async def payment_event_getter(self, session: AsyncSession) -> interfaces.GetPaymentEventInterface:
        return gateways.GetPaymentEventGateway(session)

    @provide(scope=Scope.REQUEST)
    async def payment_event_updator(self, session: AsyncSession) -> interfaces.UpdatePaymentEventInterface:
        return gateways.UpdatePaymentEventGateway(session)
