from abc import abstractmethod
from typing import Protocol
import uuid

from db.domain import PaymentEventModel


class GetPaymentEventInterface(Protocol):

    @abstractmethod
    async def get_by_id(self, event_id: int) -> PaymentEventModel | None:
        ...

    @abstractmethod
    async def get_by_order_id(self, order_id: uuid.UUID) -> list[PaymentEventModel]:
        ...

    @abstractmethod
    async def get_unlinked_events(self) -> list[PaymentEventModel]:
        ...
