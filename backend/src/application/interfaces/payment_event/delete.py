from abc import abstractmethod
from typing import Protocol
import uuid


class DeletePaymentEventInterface(Protocol):

    @abstractmethod
    async def delete_by_id(self, event_id: int) -> None:
        ...

    @abstractmethod
    async def delete_by_order_id(self, order_id: uuid.UUID) -> None:
        ...
